# dashboard/

- `dashboard.png` (hoặc `dashboard.pdf`): ảnh chụp toàn bộ dashboard, **bắt buộc**.
- Nguồn, chọn một: link Google Sheets hoặc Looker Studio (để quyền xem) ghi trong `2-metrics-dashboard.md`; hoặc file `.xlsx`; hoặc file `.html`.
- File nguồn **chỉ chứa bảng đã tổng hợp**, không dán data gốc hay chữ người học vào.

## Tái tạo

Trong thư mục gốc repo, chạy `python scripts/analysis.py --data data --out work/dashboard/numbers` rồi `python work/dashboard/build_dashboard.py`. Cần cài pandas. Script đầu tạo `chat_vi_tri.csv` cấp từng tin để tổng hợp; tệp này được `.gitignore` loại khỏi Git và không được công khai. HTML chỉ nhúng số đếm theo nhóm. Xuất lại PNG bằng trình duyệt khi HTML thay đổi.
