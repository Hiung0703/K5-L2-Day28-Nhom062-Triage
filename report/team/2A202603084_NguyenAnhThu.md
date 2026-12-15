# Báo cáo cá nhân · Day 28

- **MSSV:** `2A202603084`
- **Họ và tên:** Nguyễn Anh Thư
- **Mã nhóm và vai trò:** `NHOM062` — Trưởng phân loại (P2) & Trưởng sửa nhãn (P3)

## Việc đã thực hiện

- **T4 (45–90′):** Sinh mẫu cố định [ket-qua/sample40.json](../../ket-qua/sample40.json) theo mã `NHOM062`, điều phối phân công 40 episode (trực tiếp làm 14 episode mục 1–14, phản biện chéo ≥ 5 episode), rà trùng và kiểm đủ `40/40` bằng chứng có số, xuất [ket-qua/triage.json](../../ket-qua/triage.json).
- **T5 (90–110′):** Tổng hợp các lỗi `LBL` có căn cứ LiDAR rõ (nhãn ảo `0` điểm, nhãn trùng chồng lấn `IoU ≥ 0,72–1,00`, track gộp/đứt, lật class/hướng và phình kích thước), kiểm tra tuần tự từng dòng từ trên xuống và xuất `30/30` thao tác hợp lệ tại [ket-qua/fixes.csv](../../ket-qua/fixes.csv).
- **T6:** Hoàn thiện mục "Căn cứ sửa nhãn" trong [report/team/group_report.md](group_report.md).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Kiểm tra lại toàn bộ `30` dòng trong `fixes.csv` theo đúng logic tuần tự của `error_triage.html` (bao gồm ID mới `30016` sinh ra từ lệnh `split` ở dòng 16 trước khi `merge` ở dòng 17) và xác minh các nhãn bị xóa đều có `0` điểm trên cả `support.csv` lẫn dữ liệu LiDAR gốc (không xóa nhầm xe thật thuộc vùng mất điểm phía sau).
- **Điều đã học:** Sửa nhãn phải dựa tuyệt đối vào bằng chứng vật lý từ điểm LiDAR và nhất quán hình học track chứ không sửa để chiều theo dự đoán v2; đồng thời luôn phải kiểm tra ID phát sinh sau thao tác tách/gộp theo đúng thứ tự thực thi.
