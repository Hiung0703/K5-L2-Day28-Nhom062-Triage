# Tái lập số liệu — Nhóm 062 (`NHOM062`)

Lệnh đã chạy (dán nguyên văn):

```
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
python -m evalkit --metrics all --v1 --consecutive-idsw
python -m evalkit --metrics all --consecutive-idsw
python -m evalkit --metrics all --v1 --iou 0.5
python -m evalkit --metrics all --iou 0.5
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,4% | 0,0 điểm % | 5683 / 6816 | Khớp hoàn toàn với `model_report.json` (83,38%) |
| Recall | v2 | 79,8% | 79,8% | 0,0 điểm % | 5438 / 6816 | Khớp hoàn toàn với `model_report.json` (79,78%), giảm 3,6 điểm % so với v1 |
| Precision | v1 | 96,8% | 96,8% | 0,0 điểm % | 5683 / 5869 | Khớp hoàn toàn với `model_report.json` (96,83%) |
| Precision | v2 | 95,9% | 95,9% | 0,0 điểm % | 5438 / 5673 | Khớp hoàn toàn với `model_report.json` (95,86%), giảm 1,0 điểm % so với v1 |
| IDSW | v1 | 49 | 49 | 0 | 49 lần đổi ID (27 nếu chỉ đếm frame liền kề) | Khớp công bố; đếm mọi lần đổi `pred_id` giữa hai lần khớp của cùng track nhãn |
| IDSW | v2 | 94 | 94 | 0 | 94 lần đổi ID (51 nếu chỉ đếm frame liền kề) | Khớp công bố; tăng 45 lần (+91,8%) so với v1 |
| Frag | v1 | 207 | 207 | 0 | 207 đoạn đứt (`Σ max(0, số_đoạn_khớp - 1)`) | Khớp công bố |
| Frag | v2 | 225 | 225 | 0 | 225 đoạn đứt (`Σ max(0, số_đoạn_khớp - 1)`) | Khớp công bố; tăng 18 lần (+8,7%) so với v1 |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. IDSW và Frag là số đếm sự kiện:
- **Cách đếm IDSW:** Trên từng track nhãn (`track_id`), xét các frame có khớp (`lab_match >= 0`); mỗi lần `pred_id` hiện tại khác `pred_id` của lần khớp gần nhất trước đó (kể cả cách quãng frame bị miss) tính 1 IDSW. Nếu bật `--consecutive-idsw` (chỉ tính khi lần khớp trước ở frame `f - 1`), v1 còn 27 và v2 còn 51 — chứng tỏ gần một nửa số IDSW (22/49 ở v1; 43/94 ở v2) xảy ra sau khoảng bị miss/đứt đoạn.
- **Cách đếm Frag:** Trên từng track nhãn, đếm số đoạn frame liên tiếp được khớp rồi lấy `max(0, số_đoạn - 1)` và cộng dồn trên toàn bộ track.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% (1431/1662) | 98,7% (1431/1450) | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% (987/1079) | 100,0% (987/987) | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% (869/1155) | 86,4% (869/1006) | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% (1110/1422) | 98,7% (1110/1125) | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% (1286/1498) | 98,8% (1286/1301) | 9 | 41 |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% (1350/1662) | 98,0% (1350/1378) | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,3% (931/1079) | 98,9% (931/941) | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,4% (825/1155) | 85,1% (825/969) | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% (1071/1422) | 97,5% (1071/1099) | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% (1261/1498) | 98,1% (1261/1286) | 16 | 43 |

## Giao thức đã kiểm

- Ngưỡng IoU: `BEV IoU >= 0,3` (mặc định). Kiểm tra độ nhạy tại `--iou 0.5`: Recall v1 còn `82,1% (5598/6816)`, Precision `95,4% (5598/5869)`, IDSW `48`, Frag `221`; Recall v2 còn `78,6% (5359/6816)`, Precision `94,5% (5359/5673)`, IDSW `92`, Frag `233`. Xu hướng suy giảm của v2 so với v1 (~3,5 điểm % Recall và ~1,9 lần IDSW) giữ nguyên, không nhạy với ngưỡng IoU.
- Cách khớp: Khớp tham lam (greedy) theo cặp có BEV IoU cao nhất trước trong từng frame.
- Có xét class không: Không (`class_agnostic = true`); nên các cặp lệch class vẫn được tính vào TP của Recall/Precision và chỉ hiện ra khi phân tích episode `cls` hoặc cắt lát theo class.
- Cách gộp sequence: Cộng dồn tử số và mẫu số qua 5 sequence rồi mới chia (micro-average).
- Đối chiếu công bố: Số đo của nhóm khớp 100% với `model_report.json` của đội mô hình ở mọi chỉ số gộp và từng sequence. Tuy nhiên, nhận định "v2 ổn định hơn ở xe lớn" và quy lỗi toàn bộ cho nhãn cần kiểm chứng tiếp bằng cắt lát (`slices.md`) và phân loại 40 episode (`triage.json`).
