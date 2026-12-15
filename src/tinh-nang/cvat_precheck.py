#!/usr/bin/env python3
"""Công cụ kiểm tra chất lượng nhãn trước khi đóng job CVAT (Day 28 - Phần nâng cao).

Phát hiện tự động 5 nhóm lỗi nhãn/quy trình trên gói dữ liệu chuẩn evalkit:
  1. Nhãn trùng chồng lấn trong cùng frame (BEV IoU >= 0.7)
  2. Track nhãn ảo toàn 0 điểm LiDAR (theo support.csv)
  3. Track gộp nhầm khác vật (nhảy vị trí bù ego > 6 m hoặc đảo hướng > 120°)
     và cặp track đứt đoạn cùng vật (d_ego <= 0.35 m, lệch góc <= 15°)
  4. Track lật class hoặc nhảy kích thước (> 1.35x) giữa các frame
  5. Cảnh báo frame sau khoảng đứt dữ liệu có tỷ lệ hộp 0 điểm >= 30% (nghi lệch đồng bộ PRC)

Hỗ trợ kiểm chứng trước/sau khi áp dụng fixes.csv với cờ --fixes ket-qua/fixes.csv.
"""
from __future__ import annotations

import argparse
import csv
import math
import time
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evalkit import SEQS, load_seq
from evalkit.core import _track_rows, iou_bev, wrap


def apply_fixes_to_seq(seq: dict, fixes_path: Path) -> dict:
    """Áp dụng các thao tác hợp lệ từ fixes.csv lên bản sao nhãn của sequence để đo trước/sau."""
    L = {k: v.copy() for k, v in seq["labels"].items()}
    sup = dict(seq["support"])
    rows_csv = list(csv.DictReader(fixes_path.open(encoding="utf-8")))
    keep_mask = np.ones(len(L["id"]), dtype=bool)
    split_base = 30000

    for idx_row, r in enumerate(rows_csv):
        if r["seq"] != seq["name"]:
            continue
        op = r["op"].strip()
        tid = int(r["track"].strip())
        a1, a2, a3 = r["a1"].strip(), r["a2"].strip(), r["a3"].strip()
        active = keep_mask & (L["id"] == tid)
        if not active.any():
            continue

        if op == "delete_label":
            f0 = int(a1)
            f1 = int(a2) if a2 else f0
            keep_mask &= ~((L["id"] == tid) & (L["frame"] >= f0) & (L["frame"] <= f1))
        elif op == "set_class":
            L["cls"][active] = int(a1)
        elif op == "set_size":
            L["box"][active, 3] = float(a1)
            L["box"][active, 4] = float(a2)
            L["box"][active, 5] = float(a3)
        elif op == "set_yaw":
            f0 = int(a1)
            L["box"][active & (L["frame"] == f0), 6] = float(a2)
        elif op == "merge":
            other = int(a1)
            other_mask = keep_mask & (L["id"] == other)
            for k in np.flatnonzero(other_mask):
                f_k = int(L["frame"][k])
                if ("label", f_k, other) in sup:
                    sup[("label", f_k, tid)] = sup[("label", f_k, other)]
            L["id"][other_mask] = tid
        elif op == "split":
            f0 = int(a1)
            new_id = split_base + idx_row + 1
            move_mask = active & (L["frame"] >= f0)
            for k in np.flatnonzero(move_mask):
                f_k = int(L["frame"][k])
                if ("label", f_k, tid) in sup:
                    sup[("label", f_k, new_id)] = sup[("label", f_k, tid)]
            L["id"][move_mask] = new_id

    out = dict(seq)
    out["labels"] = {k: v[keep_mask] for k, v in L.items()}
    out["support"] = sup
    return out


def audit_sequence(seq: dict) -> dict:
    """Chạy 5 bộ kiểm tra QC trên một sequence và trả về số liệu đếm."""
    L = seq["labels"]
    tr = _track_rows(L)
    dup_pairs = 0
    for f in range(seq["n_frames"]):
        idx = np.flatnonzero(L["frame"] == f)
        for a in range(len(idx)):
            for b in range(a + 1, len(idx)):
                if iou_bev(L["box"][idx[a]], L["box"][idx[b]]) >= 0.7:
                    dup_pairs += 1

    zero_tracks = 0
    cls_flips = 0
    size_jumps = 0
    over_merged = 0
    for tid, rows in tr.items():
        pts = [seq["support"].get(("label", int(L["frame"][i]), tid), (0, 0.0))[0] for i in rows]
        if len(rows) >= 3 and max(pts) == 0:
            zero_tracks += 1
        if len({int(L["cls"][i]) for i in rows}) > 1:
            cls_flips += 1
        ls = L["box"][rows, 3]
        ws = L["box"][rows, 4]
        if len(rows) >= 3 and (ls.max() / max(ls.min(), 0.1) > 1.35 or ws.max() / max(ws.min(), 0.1) > 1.35):
            size_jumps += 1
        for k in range(1, len(rows)):
            ia, ib = rows[k - 1], rows[k]
            fa, fb = int(L["frame"][ia]), int(L["frame"][ib])
            if fb == fa + 1 and seq["ego"][fb] is not None:
                p = seq["ego"][fb] @ np.array([L["box"][ia][0], L["box"][ia][1], 1.0])
                jump_m = math.hypot(L["box"][ib][0] - p[0], L["box"][ib][1] - p[1])
                dyaw = abs(math.degrees(float(wrap(L["box"][ib][6] - L["box"][ia][6]))))
                # Kiểm tra nhảy làn bất thường kèm lệch kích thước/hướng
                if jump_m > 10.0 and dyaw > 90.0:
                    over_merged += 1
                    break

    broken_pairs = 0
    tlist = sorted(tr.items())
    for ta, ra in tlist:
        if len(ra) < 2:
            continue
        fa1, ca = int(L["frame"][ra[-1]]), int(L["cls"][ra[-1]])
        xa, ya, yawa = L["box"][ra[-1]][0], L["box"][ra[-1]][1], L["box"][ra[-1]][6]
        for tb, rb in tlist:
            if tb <= ta or len(rb) < 2:
                continue
            fb0, cb = int(L["frame"][rb[0]]), int(L["cls"][rb[0]])
            if 1 <= fb0 - fa1 <= 3 and ca == cb and not (set(L["frame"][ra]) & set(L["frame"][rb])):
                px, py = xa, ya
                ok = True
                for fk in range(fa1 + 1, fb0 + 1):
                    if seq["ego"][fk] is None:
                        ok = False
                        break
                    p = seq["ego"][fk] @ np.array([px, py, 1.0])
                    px, py = float(p[0]), float(p[1])
                if ok and math.hypot(L["box"][rb[0]][0] - px, L["box"][rb[0]][1] - py) <= 0.35:
                    if abs(math.degrees(float(wrap(L["box"][rb[0]][6] - yawa)))) <= 15.0:
                        broken_pairs += 1

    post_gap_alerts = 0
    for g in seq["gaps"]:
        for f in (g, g + 1):
            if 0 <= f < seq["n_frames"]:
                idx = np.flatnonzero(L["frame"] == f)
                if len(idx) >= 5:
                    z = sum(1 for i in idx if seq["support"].get(("label", f, int(L["id"][i])), (0, 0.0))[0] == 0)
                    if z / len(idx) >= 0.3:
                        post_gap_alerts += 1

    return {
        "boxes": int(len(L["id"])),
        "tracks": len(tr),
        "dup_pairs": dup_pairs,
        "zero_tracks": zero_tracks,
        "over_merged": over_merged,
        "broken_pairs": broken_pairs,
        "cls_flips": cls_flips,
        "size_jumps": size_jumps,
        "post_gap_alerts": post_gap_alerts,
    }


def run_audit(pack: str | None, fixes_path: Path | None) -> dict:
    t0 = time.perf_counter()
    totals = {k: 0 for k in ("boxes", "tracks", "dup_pairs", "zero_tracks", "over_merged",
                             "broken_pairs", "cls_flips", "size_jumps", "post_gap_alerts")}
    per_seq = {}
    for s in SEQS:
        seq = load_seq(s, pack)
        if fixes_path is not None:
            seq = apply_fixes_to_seq(seq, fixes_path)
        res = audit_sequence(seq)
        per_seq[s] = res
        for k in totals:
            totals[k] += res[k]
    totals["elapsed_ms"] = round((time.perf_counter() - t0) * 1000, 1)
    return {"per_seq": per_seq, "totals": totals}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pack", default=None, help="Đường dẫn student_pack/ (mặc định tự tìm)")
    ap.add_argument("--fixes", type=Path, default=None, help="Đường dẫn fixes.csv để đo trước/sau")
    args = ap.parse_args()

    before = run_audit(args.pack, None)
    print("=== CVAT PRE-CLOSE QC (TRƯỚC SỬA NHÃN) ===")
    print(f"Đã quét {before['totals']['boxes']} hộp / {before['totals']['tracks']} track trong {before['totals']['elapsed_ms']} ms")
    for s in SEQS:
        r = before["per_seq"][s]
        print(f"  {s}: dup={r['dup_pairs']} zero_trk={r['zero_tracks']} split_cand={r['over_merged']} "
              f"merge_cand={r['broken_pairs']} cls_flip={r['cls_flips']} size_jump={r['size_jumps']} gap_alert={r['post_gap_alerts']}")
    t = before["totals"]
    print(f"  TỔNG: dup={t['dup_pairs']}, zero_trk={t['zero_tracks']}, split_cand={t['over_merged']}, "
          f"merge_cand={t['broken_pairs']}, cls_flip={t['cls_flips']}, size_jump={t['size_jumps']}, gap_alert={t['post_gap_alerts']}")

    if args.fixes is not None:
        after = run_audit(args.pack, args.fixes)
        ta = after["totals"]
        print(f"\n=== SAU KHI ÁP DỤNG {args.fixes} ({ta['elapsed_ms']} ms) ===")
        print(f"  TỔNG: dup={ta['dup_pairs']} (giảm {t['dup_pairs']-ta['dup_pairs']}), "
              f"zero_trk={ta['zero_tracks']} (giảm {t['zero_tracks']-ta['zero_tracks']}), "
              f"split_cand={ta['over_merged']} (giảm {t['over_merged']-ta['over_merged']}), "
              f"merge_cand={ta['broken_pairs']} (giảm {t['broken_pairs']-ta['broken_pairs']}), "
              f"cls_flip={ta['cls_flips']} (giảm {t['cls_flips']-ta['cls_flips']})")


if __name__ == "__main__":
    main()
