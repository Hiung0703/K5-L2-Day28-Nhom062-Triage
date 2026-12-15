# Báo cáo cá nhân · Day 28

- **MSSV:** `2A202603062`
- **Họ và tên:** Hồ Xuân Hùng
- **Mã nhóm và vai trò:** `NHOM062` — Lead · Điều phối (P5) & Trưởng báo cáo (P4)

## Việc đã thực hiện

- **T1 (0–10′):** Khởi tạo phân công nhóm 3 người tại [TEAM.md](../../TEAM.md), chốt mã nhóm `NHOM062`, kiểm tra môi trường và gói dữ liệu bằng `python check_setup.py` ("Sẵn sàng.", 9/9 test `pytest` pass) và kiểm tra `.gitignore` để bảo đảm dữ liệu VinFast không bị đưa vào Git.
- **T4 (45–90′):** Trực tiếp phân loại 13 episode (mục 28–40 của mẫu 40) và phản biện chéo ≥ 5 episode của thành viên khác, đóng góp vào [ket-qua/triage.json](../../ket-qua/triage.json).
- **T5 & T6 (90–135′):** Điều phối mốc nộp `fixes-d28` (110′) và `nop-d28` (135′); chủ trì tổng hợp [report/team/group_report.md](group_report.md), [ket-qua/decision.md](../../ket-qua/decision.md) và biên soạn slide [ket-qua/present.pdf](../../ket-qua/present.pdf).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Tự kiểm chứng lại chênh lệch recall thường (`83,4% → 79,8%`, giảm `3,6` điểm %) so với recall có trọng số theo class (`1, 1, 2, 2, 3`: `83,52% → 76,25%`, giảm `7,27` điểm %) bằng `evalkit` trên toàn bộ `6816` hộp nhãn.
- **Điều đã học:** Một chỉ số gộp trung bình có thể che giấu sụt giảm nghiêm trọng ở nhóm đối tượng dễ tổn thương (`cls=5` giảm `40,2` điểm %) và che lấp lỗi hệ thống mới ở xe lớn (`30` episode `size` ở `cls=3`). Việc dùng bằng chứng định lượng và quyết định **Rework** có điều kiện giúp tránh phát hành bản mô hình không an toàn.
