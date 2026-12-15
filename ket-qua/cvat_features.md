# Tính năng CVAT cần có — Nhóm 062 (`NHOM062`) · Phần nâng cao

Thực hiện: Nhóm 062 (Hồ Xuân Hùng `2A202603062`, Nguyễn Xuân Anh `2A202603117`, Nguyễn Anh Thư `2A202603084`).

Ít nhất 5 tính năng gắn trực tiếp với các vấn đề nhóm đã gặp trong [metrics_repro.md](metrics_repro.md), [slices.md](slices.md) và [triage.json](triage.json).

| # | Vấn đề (sequence / track / episode, kèm số) | Hành vi mong muốn trong CVAT | Ưu tiên và lý do | Đo trước / sau bằng gì |
| --- | --- | --- | --- | --- |
| 1 | **Nhãn trùng chồng lấn cùng vật khác ID/class:** Phát hiện `31` cặp hộp trùng `BEV IoU ≥ 0,7` trên `sequence_01, 02, 03, 05` (riêng cụm `L1339/L1350/L1385/L1404/L1434` ở `seq1` có `IoU = 0,88–0,96`), gây ra `5/40` episode mẫu (`01-id-P20318-58`, `01-id-L1339-43`, `05-cls-L1447-33`, `05-cls-L1490-39`, `05-id-L1490-40`). | Khi annotator vẽ/kéo hộp hoặc bấm **Validate / Save job**, CVAT tự quét từng frame và bật cảnh báo đỏ nếu hai hộp khác `track_id` có `BEV IoU ≥ 0,7`, kèm nút nhảy nhanh tới frame trùng để giữ 1 ID. | **P0 (Khẩn cấp)** — Tốn `7` dòng trong ngân sách `30` thao tác sửa nhãn (`25` hộp trùng) và trực tiếp làm tăng IDSW/lỗi class giả. | Số cặp trùng `BEV IoU ≥ 0,7` trước/sau (hiện `31 → 7` cặp sau 7 thao tác `fixes.csv`). |
| 2 | **Hộp nhãn rỗng `0` điểm LiDAR & đếm điểm theo track:** Lát `< 8` điểm trên `888` hộp chỉ đạt recall `8,2%` (v1) và `8,0%` (v2); riêng `19` track có `0` điểm suốt `≥ 3` frame (trong đó `8` track `40` hộp có `0` điểm cả trên LiDAR gốc như `04-miss-L1347-28`, `04-miss-L1365-34`). | Hiển thị badge `n_points` ngay trên hộp 3D và đồ thị số điểm theo frame trong panel track; tự tô vàng các track có `0` điểm ≥ 3 frame liên tiếp khi bấm **Pre-close Check** (phân biệt hộp rỗng cục bộ với vùng mất điểm toàn cục). | **P0 (Khẩn cấp)** — Ngăn nhãn ảo lọt vào tập đánh giá (`8/30` lệnh xóa của nhóm dành cho nhãn `0` điểm). | Số track `0` điểm toàn phần còn sót khi đóng job (giảm `19 → 11` track ở 8 thao tác `fixes.csv`). |
| 3 | **Gộp nhầm hoặc đứt gãy track ID (`split` / `merge`):** Nhóm phát hiện `25` cặp track đứt đoạn cùng class (`d_ego ≤ 0,35 m`, `Δyaw ≤ 15°`) và các track gộp nhầm như `04-id-L1330-28` (nhảy `14 m` ngang làn và đảo `173°` tại `f28`). | Khi annotator kết thúc hoặc nối track, CVAT tính dịch chuyển bù chuyển động ego (`ego.json`): hiện gợi ý **Gộp track** nếu `d_ego ≤ 0,35 m` trong `1–3` frame kế tiếp, và khóa cảnh báo **Kiểm tra tách track** nếu vị trí/yaw nhảy bất thường. | **P1 (Cao)** — Giảm lỗi đứt track nhân tạo và tách/gộp nhầm, tránh quy oan IDSW cho mô hình. | Số cặp đứt đoạn `merge_cand` & số track gộp nhầm trước/sau (`merge_cand` giảm `25 → 19` sau 6 lệnh `merge`). |
| 4 | **Khóa kích thước & nhất quán class theo track:** Có `12` track tự đổi `cls` giữa chừng (như `seq1 L1182`, `seq3 L1130`, `seq5 L1447`) và `133` track có bước nhảy kích thước `> 1,35×` (như `04-size-L1348-29` nhảy diện tích `5,70 m²`, cao `2,28 m` vs cụm LiDAR `1,62 m`). | Thêm khóa **Lock `l, w, h` & `cls` theo track**: khi đổi kích thước hoặc class ở một frame, CVAT hỏi "Áp dụng cho cả track hay tách track mới?", đồng thời đối chiếu chiều cao `Δz` cụm điểm LiDAR để cảnh báo hộp phình quá `0,4 m`. | **P1 (Cao)** — Giảm nhiễu kích thước/class ở nhãn (`LBL`), giúp phân biệt rõ lỗi co hộp của mô hình (`cls=3` ở v2). | Số track lật `cls` (`12 → 8` sau 4 lệnh `set_class`) và số track vượt ngưỡng `Δz` LiDAR. |
| 5 | **Cảnh báo lệch đồng bộ sau khoảng đứt dữ liệu (`PRC`):** Sau khoảng đứt `f=21` ở `sequence_03`, recall cả v1 và v2 sụt xuống `7,6% (9/118)` ở `f=22–30` vì `21/35` nhãn ở `f=22` có `0` điểm (lệch `1` frame so với LiDAR). | Khi mở hoặc kiểm tra sequence có `ego.gaps`, CVAT vẽ vạch đứng đỏ tại các frame khoảng đứt và bật **Gap Sync Alert** nếu tỷ lệ hộp `0` điểm tăng đột biến `≥ 30%` ngay tại frame `gap` hoặc `gap + 1`. | **P0 (Khẩn cấp)** — Phát hiện sớm lỗi quy trình `PRC` chỉ trong `1` giây trước khi gán nhãn tiếp trên khung bị lệch. | Thời gian phát hiện lỗi lệch frame sau gap (từ dò tay ~`15–20` phút xuống `< 1` giây với `gap_alert = 1` ở `seq3`). |

---

## Tính năng đã làm (phần B)

- **Tên tính năng:** `CVAT Pre-Close QC Checker` — Công cụ kiểm tra tự động trước khi đóng job CVAT (hiện thực hóa các tính năng **#1, #2, #3, #4, #5**).
- **Mã nguồn:** [src/tinh-nang/cvat_precheck.py](file:///d:/Vin/Day28/K5-L2-Day28-Nhom062-Triage/src/tinh-nang/cvat_precheck.py)
- **Cách chạy (tối đa 5 dòng, chạy trên dữ liệu đã giao `student_pack/`):**

```sh
python src/tinh-nang/cvat_precheck.py
python src/tinh-nang/cvat_precheck.py --fixes ket-qua/fixes.csv
```

- **Con số đo hiệu quả thực tế trên `student_pack`:**
  - Quét toàn bộ **`6816` hộp nhãn / `1763` track** qua `5` sequence trong **`532,1 ms`** (so với rà thủ công từng sequence/frame mất hàng chục phút).
  - Phát hiện tự động ngay **`31` cặp nhãn trùng (`IoU ≥ 0,7`)**, **`19` track `0` điểm**, **`25` cặp track đứt đoạn**, **`12` track lật class**, **`15` nghi vấn gộp nhầm** và **`1` cảnh báo lệch đồng bộ sau khoảng đứt tại `sequence_03`** (`gap_alert=1`).
  - Khi kiểm chứng trước/sau với `--fixes ket-qua/fixes.csv` (`515,9 ms`): giảm **`31 → 7`** cặp trùng (`-77,4%`), **`19 → 11`** track `0` điểm, **`25 → 19`** cặp đứt đoạn và **`12 → 8`** track lật class.
- **Phạm vi đã làm được và chưa làm được:**
  - *Đã làm được:* Chạy trực tiếp trên cấu trúc chuẩn `student_pack/` qua API `evalkit`, xuất thống kê theo từng sequence, đo được mức cải thiện trước/sau của `fixes.csv` và bắt đúng `100%` cảnh báo lệch đồng bộ sau khoảng đứt ở `sequence_03`.
  - *Chưa làm được:* Mới chạy dạng CLI đọc CSV/JSON xuất từ CVAT (chưa gắn nút plugin UI trực tiếp lên giao diện web CVAT); chưa phân biệt tự động trong `zero_trk` đâu là nhãn ảo thật sự và đâu là vùng mất điểm cảm biến `SNS` (cần đối chiếu LiDAR gốc như đã làm ở bước T5); bộ đếm `size_jump` (`133`) còn nhạy với dao động hợp lệ khi xe máy/người đi bộ bị che khuất một phần; `split_cand` dựa trên `jump_m > 10 m & dyaw > 90°` vẫn có thể báo nhầm xe ngược chiều chạy nhanh nếu chưa trừ vận tốc tương đối.
- **Trình diễn demo ≤ 2 phút:** Trình diễn trực tiếp lệnh `python src/tinh-nang/cvat_precheck.py --fixes ket-qua/fixes.csv` ngay sau Slide 6 của [ket-qua/present.pdf](file:///d:/Vin/Day28/K5-L2-Day28-Nhom062-Triage/ket-qua/present.pdf).
