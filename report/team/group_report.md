# Báo cáo gửi đội mô hình — Nhóm 062 (`NHOM062`)

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

Đánh giá độc lập cho thấy nhận định "nguyên nhân suy giảm của v2 nằm ở nhãn và v2 ổn định hơn ở xe lớn" là **không chính xác**: `85,7%` phần suy giảm recall (`210/245` TP) đến từ lỗi mô hình v2 bỏ sót người đi bộ (`cls=5` tụt `-40,2` điểm %) và v2 đồng thời phát sinh `30` episode cắt ngắn chiều dài xe lớn (`cls=3`, so với `0` ở v1) cùng IDSW tăng gần gấp đôi (`49 → 94`). Ngoài lỗi mô hình, dữ liệu còn tồn tại vùng mất điểm LiDAR (`< 8` điểm chỉ đạt `8,0%` recall ở cả hai bản), lệch `1` frame sau khoảng đứt ở `sequence_03` (`7,6%` recall ở cả hai bản) và một số lỗi nhãn đã được nhóm xử lý bằng `30` thao tác có bằng chứng LiDAR trong `fixes.csv`.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp `v1 = 83,4% (5683/6816)`, `v2 = 79,8% (5438/6816)`. Chênh lệch = `-3,6` điểm phần trăm (`-245` TP).

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | ---: | ---: |
| MDL | 16 | 40 |
| LBL | 12 | 40 |
| SNS | 10 | 40 |
| PRC | 2 | 40 |

**Giới hạn quy phần suy giảm từ mẫu 40:** Chưa đủ chứng cứ để quy trực tiếp tỷ lệ chênh lệch recall `v1 → v2` chỉ từ bảng đếm mẫu 40 episode của v2, vì công cụ lấy mẫu ưu tiên tối đa `24` episode cấu trúc (`id/cls/yaw/size`) và các `miss/fp` kéo dài từ `3` frame. Tuy nhiên, khi **so trực tiếp trên cùng `6816` hộp nhãn giữa v1 và v2**, lát `cls=5` giảm `-40,2` điểm % (`441/522 → 231/522`, riêng hộp `≥ 8` điểm giảm `433/458 → 225/458`), chiếm `210/245` (`85,7%`) tổng TP bị mất của v2; trong khi các nguyên nhân `SNS` (`< 8` điểm: `73/888` vs `71/888`) và `PRC` (`seq3 f22–30`: `9/118` cả hai bản) ảnh hưởng gần như tương đương lên cả v1 và v2.

## Căn cứ sửa nhãn

Nhóm nộp `30` thao tác trong `ket-qua/fixes.csv` dựa hoàn toàn trên đo đạc điểm LiDAR và nhất quán hình học track (không sửa cho khớp dự đoán v2):
- **Thao tác 1–8 (`delete_label`):** Xóa 8 track nhãn ảo (`40` hộp) có `0` điểm LiDAR bên trong hộp ở cả `support.csv` lẫn dữ liệu LiDAR gốc suốt `5` frame liên tiếp.
- **Thao tác 9–15 (`delete_label`):** Xóa 7 cụm nhãn trùng lặp chồng lấn cùng vật với `IoU ≥ 0,72–1,00` (`25` hộp trùng) gây nhiễu ID và class.
- **Thao tác 16–18 (`split`, `merge`):** Tách 2 track bị gộp nhầm giữa các xe khác làn (nhảy ngang làn / đảo hướng `173°`) và gộp phần đúng vật về đúng track gốc.
- **Thao tác 19–23 (`merge`):** Gộp 5 cặp track cùng class bị đứt đoạn ngắn khi khoảng cách bù chuyển động ego `≤ 0,08 m` và lệch góc `≤ 2,7°`.
- **Thao tác 24–27 (`set_class`):** Chuẩn hóa class cho 4 track bị lật class đơn lẻ 1–2 frame mâu thuẫn với đa số frame và kích thước điểm LiDAR.
- **Thao tác 28–29 (`set_size`):** Thu gọn kích thước 2 track ô tô bị phình hộp vượt quá phân bố điểm LiDAR đo được (chiều cao cụm điểm thực ~`1,62 m` và ~`1,16 m` thay cho nhãn ~`2,28 m` và ~`1,99 m`).
- **Thao tác 30 (`set_yaw`):** Sửa 1 frame lật hướng `180°` ngược hẳn hướng chuyển động bù ego (`-2,99 rad`).
- **Chất lượng nhãn khôi phục:** Cập nhật sau khi Coach trả kết quả chấm mốc `fixes-d28`. (Các thao tác không hỗ trợ bởi 6 lệnh cơ bản như thêm mới hộp cho xe thật bị thiếu nhãn hoặc dịch đồng bộ `1` frame ở `sequence_03` được chuyển sang mục khuyến nghị.)

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | **MDL** | Recall `cls=5` giảm `40,2` điểm % (`84,5% → 44,3%`); `cls=3` phát sinh `30` episode lỗi kích thước (vs `0` ở v1); IDSW tăng `49 → 94` (`+91,8%`) | Không phát hành v2; huấn luyện/cân bằng lại nhánh người đi bộ và chuẩn hóa hồi quy kích thước xe lớn, thêm cổng kiểm thử theo class trước phát hành | **Cao** |
| 2 | **PRC / SNS** | `sequence_03 f22–30` sau khoảng đứt `f21` chỉ đạt `7,6%` recall (`9/118`) ở cả v1 và v2; lát `< 8` điểm LiDAR chỉ đạt `8,2%` (v1) và `8,0%` (v2) trên `888` hộp (gồm vùng mất điểm phía sau/trước theo cung góc) | Kiểm tra pipeline đồng bộ timestamp sau khoảng đứt dữ liệu và kiểm định vùng phủ cảm biến LiDAR đầu vào | **Cao** |
| 3 | **LBL** | `12/40` episode mẫu liên quan lỗi nhãn (nhãn trùng `IoU ≥ 0,88`, nhãn ảo `0` điểm, thiếu nhãn vật thật >2000 điểm, tách/gộp nhầm track) | Áp dụng `30` thao tác trong `fixes.csv`; bổ sung kiểm tra tự động trùng hộp `IoU > 0,7`, hộp `0` điểm và nhảy kích thước/hướng trên CVAT trước khi duyệt | **Trung bình–Cao** |

## Recall có trọng số theo class

Chọn trọng số dương theo mức độ rủi ro an toàn giao thông: `cls=1` (ô tô con): **1**; `cls=2` (SUV/MPV): **1**; `cls=3` (xe buýt/tải lớn): **2**; `cls=4` (xe máy, VRU): **2**; `cls=5` (người đi bộ, VRU dễ tổn thương nhất): **3**. Dùng cùng bộ trọng số và giao thức khớp BEV `IoU ≥ 0,3` cho cả hai bản (`tổng trọng số mẫu số = 9335`):

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | ---: | ---: | ---: |
| v1 | 7797 | 9335 | 83,52% |
| v2 | 7118 | 9335 | 76,25% |

So với recall thường (`83,4% → 79,8%`, giảm `3,60` điểm %), recall có trọng số giảm mạnh tới **`7,27` điểm %** (hơn gấp đôi) vì mức sụt giảm tập trung ở `cls=5` mang trọng số cao nhất. Báo cáo IDSW riêng: tăng từ **49** (v1) lên **94** (v2), trong đó `cls=1` tăng `39 → 66` và `cls=5` tăng `0 → 7`.

*Kiểm chứng đối chiếu:* Toàn bộ bảng chỉ số được nhóm đối chiếu trực tiếp bằng `python -m evalkit`, kiểm hợp lệ `triage.json`/`fixes.csv` trên `error_triage.html` và phản biện chéo giữa 3 thành viên.

## Quyết định: **Rework** — điều kiện: **Chặn phát hành v2; chỉ đánh giá phát hành lại khi đạt hồi quy `cls=5 ≥ 84%`, `0` lỗi cắt ngắn xe lớn `cls=3`, IDSW ≤ `49`, và hoàn tất rà soát đồng bộ khoảng đứt `sequence_03` + vùng mất điểm LiDAR.**

Chi tiết trong `ket-qua/decision.md`.
