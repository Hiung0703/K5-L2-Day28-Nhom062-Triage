# Thành viên và phân công · Day 28

- **Tên nhóm:** Nhóm 062 (K5-L2)
- **Mã nhóm dùng cho evalkit và giao diện:** `NHOM062`

| Họ và tên | MSSV | Vai trò | Phần việc |
| --- | --- | --- | --- |
| Hồ Xuân Hùng (Lead) | 2A202603062 | P5 (Điều phối) + P4 (Trưởng báo cáo) | Dẫn T1 & T6; giữ mốc giờ, kiểm quy tắc bảo mật, tag `fixes-d28` (110′) và `nop-d28` (135′); giữ `report/team/group_report.md`, `ket-qua/decision.md`, `ket-qua/present.pdf`; T4 làm 13 episode + phản biện chéo ≥ 5 episode. |
| Nguyễn Xuân Anh | 2A202603117 | P1 (Trưởng đánh giá) | Dẫn T2 (10–30′) & T3 (30–45′); chạy `evalkit`, giữ `ket-qua/metrics_repro.md` và `ket-qua/slices.md` (đủ tử số/mẫu số); T4 làm 13 episode + phản biện chéo ≥ 5 episode; kiểm số liệu báo cáo và recall có trọng số. |
| Nguyễn Anh Thư | 2A202603084 | P2 (Trưởng phân loại) + P3 (Trưởng sửa nhãn) | Dẫn T4 (45–90′) & T5 (90–110′); hợp nhất `ket-qua/triage.json` & `ket-qua/sample40.json` (40/40 có số); T4 làm 14 episode + phản biện chéo ≥ 5 episode; giữ `ket-qua/fixes.csv` (≤ 30 thao tác, chỉ sửa theo bằng chứng LiDAR). |

| Mã | Vai trò | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng đánh giá | T2–T3 (10–45′) | Chạy `evalkit`, giữ `metrics_repro.md` và `slices.md`; mọi số đều có tử số và mẫu số |
| P2 | Trưởng phân loại | T4 (45–90′) | Giữ `triage.json`; mỗi nguyên nhân gốc có bằng chứng bằng số |
| P3 | Trưởng sửa nhãn | T5 (90–110′) | Giữ `fixes.csv`; mỗi thao tác sửa có bằng chứng LiDAR ghi kèm |
| P4 | Trưởng báo cáo | T6 (110–135′) | Giữ `report/team/group_report.md`, `decision.md`, `present.pdf` |
| P5 | Điều phối | cả buổi | Giữ giờ, kiểm mốc nộp và tag, giữ quy tắc bảo mật dữ liệu |

## Phân công theo đặc thù nhóm 3 thành viên

- Nhóm có 3 thành viên nên gộp cặp vai trò tương thích theo dòng thời gian (tránh chồng chéo chặng):
  - **Hồ Xuân Hùng (P5 + P4):** Điều phối cả buổi + phụ trách chặng T1 và T6.
  - **Nguyễn Xuân Anh (P1):** Phụ trách toàn bộ chặng định lượng T2–T3, hỗ trợ kiểm định giả thuyết `PRC`/`SNS`/`MDL` bằng script.
  - **Nguyễn Anh Thư (P2 + P3):** Phụ trách toàn bộ chặng triage T4 và sửa nhãn T5 (chỉ chuyển sang T5 sau khi chốt mẫu 40 episode ở phút 90).
- **Chia 40 episode ở T4:** Nguyễn Anh Thư (14 episode: mục 1–14), Nguyễn Xuân Anh (13 episode: mục 15–27), Hồ Xuân Hùng (13 episode: mục 28–40). Mỗi thành viên phản biện chéo ít nhất 5 episode của thành viên khác trước khi hợp nhất ở phút 85.
- **Báo cáo cá nhân (`report/team/`):**
  - `report/team/2A202603062_HoXuanHung.md`
  - `report/team/2A202603117_NguyenXuanAnh.md`
  - `report/team/2A202603084_NguyenAnhThu.md`
