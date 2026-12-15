# Cắt lát — Nhóm 062 (`NHOM062`)

Mỗi ô recall ghi cả tỉ lệ và tử số / mẫu số (`lab_match >= 0`). Dùng cùng tập 6816 hộp nhãn cho cả v1 và v2.

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |
| --- | --- | --- | --- | --- |
| Khoảng cách 0–10 m | khoảng cách BEV từ tâm hộp nhãn tới xe ego (`< 10 m`) | 92,3% (492/533) | 91,2% (486/533) | Giảm nhẹ 1,1 điểm %; cả hai bản đều đạt trên 91% |
| Khoảng cách 10–25 m | `10 m <= d < 25 m` | 87,7% (1594/1818) | 79,8% (1451/1818) | **Giảm mạnh nhất theo khoảng cách (-7,9 điểm %)** — tập trung nhiều người đi bộ (`cls=5`) |
| Khoảng cách 25–40 m | `25 m <= d < 40 m` | 83,7% (1684/2013) | 79,3% (1596/2013) | Giảm 4,4 điểm % |
| Khoảng cách >= 40 m | `d >= 40 m` | 78,0% (1913/2452) | 77,7% (1905/2452) | Gần như không đổi (-0,3 điểm %); hai bản tương đương ở tầm xa |
| Class 1 (ô tô con) | `cls == 1` | 82,8% (3808/4597) | 82,4% (3787/4597) | Giảm nhẹ 0,5 điểm % (gần như giữ nguyên) |
| Class 2 (SUV/MPV/van) | `cls == 2` | 91,0% (202/222) | 91,0% (202/222) | Không đổi (0,0 điểm %) |
| Class 3 (xe buýt/tải lớn) | `cls == 3` | 80,6% (125/155) | 80,6% (125/155) | Recall giữ nguyên nhưng v2 sinh **30 episode lỗi kích thước (125 frame)** vs **0** ở v1 |
| Class 4 (xe máy) | `cls == 4` | 83,9% (1107/1320) | 82,8% (1093/1320) | Giảm 1,1 điểm % |
| **Class 5 (người đi bộ)** | `cls == 5` | **84,5% (441/522)** | **44,3% (231/522)** | **Suy giảm -40,2 điểm %; chiếm 210/245 (85,7%) tổng TP bị mất của v2** |
| **< 8 điểm LiDAR trong hộp** | `n_points < 8` (`src=label` trong `support.csv`) | **8,2% (73/888)** | **8,0% (71/888)** | **Thấp ở cả hai bản** (khác biệt chỉ -0,2 điểm %); không phải lỗi mới của v2 |
| `>= 8` điểm LiDAR trong hộp | `n_points >= 8` (`src=label`) | 94,6% (5610/5928) | 90,5% (5367/5928) | Riêng `cls=5 & >=8 điểm`: v1 **94,5% (433/458)** vs v2 **49,1% (225/458)** |
| Gần khoảng đứt dữ liệu | trong vòng `<= 1` frame quanh `ego.gaps` | 89,9% (968/1077) | 85,7% (923/1077) | Gộp 4 sequence có gap gần tương đương mức chung (-4,2 điểm %) |
| Ngoài khoảng đứt dữ liệu | cách `ego.gaps` > 1 frame | 82,2% (4715/5739) | 78,7% (4515/5739) | Giảm 3,5 điểm % |
| **Đoạn sau gap `f=21` của `sequence_03`** | `sequence_03`, `frame 22–30` | **7,6% (9/118)** | **7,6% (9/118)** | **Lệch 1 frame nhãn–LiDAR (`PRC`) khiến cả v1 và v2 sụt recall đồng loạt** |
| Đầu sequence | `frame 0–19` | 88,0% (2427/2758) | 83,8% (2310/2758) | Giảm 4,2 điểm % |
| Giữa sequence | `frame 20–39` | 83,2% (1808/2174) | 79,2% (1722/2174) | Giảm 4,0 điểm % |
| Cuối sequence | `frame 40–59` | 76,9% (1448/1884) | 74,6% (1406/1884) | Recall cả hai bản thấp hơn ở cuối sequence (chứa vùng mất điểm `seq1 f40–54`, `seq3 f38–50`, `seq5 f38–52`) |

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

- **Lát làm thay đổi hoàn toàn kết luận:** **Class 5 (người đi bộ)** giảm **40,2 điểm %** từ `84,5% (441/522)` xuống `44,3% (231/522)`, mất `210` trên tổng số `245` TP bị mất của toàn bộ 5 sequence (`85,7%`). Khi lọc riêng các hộp người đi bộ đủ điểm LiDAR (`n_points >= 8`), recall v2 vẫn tụt `45,4 điểm %` từ `94,5% (433/458)` xuống `49,1% (225/458)`. Điều này giải thích luôn vì sao lát `10–25 m` giảm mạnh (`-7,9 điểm %`) và bác bỏ giả thuyết của đội mô hình rằng toàn bộ suy giảm recall là do nhãn.
- Ngoài ra, dù recall của **Class 3** giữ nguyên ở `80,6% (125/155)`, v2 phát sinh **30 episode lỗi kích thước (125 frame)** (cắt ngắn chiều dài xe lớn ~36–39%) trong khi v1 có **0 episode**, bác bỏ nhận định "v2 ổn định hơn ở xe lớn".

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

1. **Hộp có `< 8` điểm LiDAR (`n_points < 8`):** Cả v1 `8,2% (73/888)` và v2 `8,0% (71/888)` đều rất thấp. Nguyên nhân gồm: (a) vùng mất điểm LiDAR theo cung góc (`SNS`) tại `seq1 f40–54`, `seq3 f38–50`, `seq4 f10–24`, `seq5 f38–52`; (b) vật bị che khuất/quá xa; và (c) một số track nhãn rỗng `0` điểm hoàn toàn (`LBL`).
2. **Đoạn ngay sau khoảng đứt `f=21` trong `sequence_03` (`f=22–30`):** Recall cả v1 và v2 đều rơi xuống **7,6% (9/118)**, rất nhiều track lỗi đồng thời (`co_eps = 93` ở `03-fp-P20173-22`), do sai lệch đồng bộ 1 frame giữa nhãn và LiDAR (`PRC`) chứ không phải do v2 kém đi.
