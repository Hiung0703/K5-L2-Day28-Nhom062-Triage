# Báo cáo cá nhân · Day 28

- **MSSV:** `2A202603117`
- **Họ và tên:** Nguyễn Xuân Anh
- **Mã nhóm và vai trò:** `NHOM062` — Trưởng đánh giá (P1)

## Việc đã thực hiện

- **T2 (10–30′):** Chạy `python -m evalkit --metrics all [--v1]`, thử nghiệm độ nhạy `--iou 0.5` và `--consecutive-idsw`, đối chiếu khớp 100% với `model_report.json` và hoàn thiện [ket-qua/metrics_repro.md](../../ket-qua/metrics_repro.md).
- **T3 (30–45′):** Thực hiện cắt lát theo khoảng cách, class 1–5, số điểm LiDAR (`< 8` điểm), vị trí frame và khoảng đứt dữ liệu (`ego.gaps`), hoàn thiện [ket-qua/slices.md](../../ket-qua/slices.md) với đầy đủ tử số và mẫu số.
- **T4 & T6:** Phân loại 13 episode (mục 15–27 của mẫu 40) và phản biện chéo ≥ 5 episode trong [ket-qua/triage.json](../../ket-qua/triage.json); kiểm chứng lại bảng số liệu `group_report.md` và recall có trọng số theo class.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Kiểm tra lại lát `sequence_03` sau khoảng đứt `f=21` (`f=22–30`) thấy recall cả v1 và v2 đều rơi xuống `7,6% (9/118)`, và đối chiếu khung thời gian cho thấy `100%` hộp nhãn ở `f=22–26` khớp với điểm LiDAR của frame `f+1` (`PRC`), tách biệt hoàn toàn khỏi lỗi mô hình.
- **Điều đã học:** Không được vội kết luận từ chỉ số gộp hay bảng đếm episode đơn lẻ; cần cắt lát đồng thời trên cùng tập hộp nhãn giữa v1 và v2 để tách bạch `MDL` (`cls=5` giảm `40,2` điểm %), `SNS` (`< 8` điểm chỉ đạt `8,0–8,2%` cả hai bản) và `PRC`.
