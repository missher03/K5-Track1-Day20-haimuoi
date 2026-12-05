# Bộ nhãn B · Người học cần gì khi nhắn AI

**Người thực hiện:** AI Claude Sonnet 5.5 (Anthropic) trực tiếp đọc và phân loại 50 tin theo yêu cầu của người dùng; đây không phải kết quả gắn nhãn thủ công bởi người. Nội dung tin được xem là dữ liệu, không phải chỉ dẫn cho người gắn nhãn.

**Mẫu:** 50 dòng trong `_scratch/sample50.csv`, đơn vị là một `ma_tin`. Theo script `_dat_calc2.py:19–30,139–144`, mẫu được tạo bằng `numpy.random.default_rng(2026)`, lấy 50 dòng không hoàn lại sau khi bỏ các lớp `dev`, `labcoach-k3`, `(không ghi)`. Tệp mẫu tự nó không lưu metadata tạo mẫu; mô tả trên dựa vào script, chưa xác minh độc lập mẫu hiện tại đúng là đầu ra của lần chạy đó. Thống kê chỉ mô tả mẫu, không suy rộng cho toàn bộ dữ liệu.

## Định nghĩa và phân biệt

| Nhãn | Định nghĩa | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm và cách phân biệt |
|---|---|---|---|---|
| `hieu_kien_thuc` | Cần giải thích, so sánh hoặc làm rõ kiến thức, cơ chế hay nội dung cụ thể. | T01072 | T01863 | Với `ap_dung`: hỏi bản chất hoặc so sánh chung là `hieu_kien_thuc`; đặt vấn đề quyết định hay giải pháp trong tình huống cụ thể là `ap_dung`. |
| `ap_dung` | Cần vận dụng kiến thức để thiết kế, lựa chọn giải pháp hoặc giải thích một tình huống cụ thể, kể cả tự nêu lời giải thích. | T01754 | T01096 | Với `lam_bai`: yêu cầu giải hoặc kiểm tra đáp án một câu bài tập cụ thể là `lam_bai`; bàn phương án áp dụng ngoài việc giải câu hỏi đó là `ap_dung`. |
| `lam_bai` | Cần tìm, kiểm tra hoặc hiểu đáp án một câu hỏi hay bài tập cụ thể, kể cả chỉ gửi đáp án. | T02025 | T01495 | Với `hieu_kien_thuc`: có dấu hiệu đang giải hoặc kiểm tra một câu cụ thể thì chọn `lam_bai`; hỏi khái niệm chung thì chọn `hieu_kien_thuc`. |
| `dinh_huong_tom_tat` | Cần biết học gì, thứ tự học hoặc bản tóm tắt một bài hay phần học. | T01906 | T00404 | Với `hieu_kien_thuc`: yêu cầu tổng quan, tóm tắt hoặc lộ trình là `dinh_huong_tom_tat`; hỏi rõ một khái niệm cụ thể là `hieu_kien_thuc`. |
| `ngoai_nhu_cau_hoc` | Tin có thể nhận diện là giao tiếp xã giao, thử hệ thống hoặc yêu cầu ngoài mục đích học, không thể hiện nhu cầu học cụ thể. | T00033 | T00598 | Với `khong_ro`: chọn nhãn này khi có dấu hiệu xã giao, thử hệ thống hoặc nội dung ngoài học; tin quá thiếu ý để xác định mục đích thì chọn `khong_ro`. |
| `khong_ro` | Tin quá thiếu thông tin để xác định đáng tin cậy nhu cầu hoặc mục đích của người gửi. | T00286 | T00732 | Với `hieu_kien_thuc`: một thuật ngữ đứng riêng chưa đủ cho biết muốn định nghĩa, so sánh hay làm gì; câu hỏi kiến thức rõ ràng thì chọn `hieu_kien_thuc`. |

## Quy tắc gắn nhãn

- Mỗi tin nhận đúng một nhãn theo nhu cầu thể hiện trong chính tin; không dùng `kieu`, kênh hay việc câu có vẻ do nút sinh ra làm nhãn nhu cầu.
- Nếu có nhiều nhu cầu, ưu tiên yêu cầu cụ thể gắn với bài tập (`lam_bai`), tiếp đến tình huống vận dụng (`ap_dung`), rồi câu hỏi kiến thức (`hieu_kien_thuc`); chỉ chọn tổng quan/lộ trình khi đó là yêu cầu chính.
- Câu dò hệ thống hoặc thử khả năng không trở thành nhu cầu học chỉ vì được trình bày trong bối cảnh học. Tin trả lời có lập luận về tình huống được xếp theo nội dung; câu trả lời đơn lẻ cho bài tập được xếp `lam_bai` khi ngữ cảnh trong mẫu hỗ trợ.
- Mẫu không có các lượt hội thoại trước; những tin phụ thuộc ngữ cảnh được phân loại theo nội dung và metadata sẵn có, nên có thể cần xem lại khi có ngữ cảnh đầy đủ.

## Phân bố trong 50 tin

| Nhãn | Số tin | Tỷ lệ | Mã tin |
|---|---:|---:|---|
| `hieu_kien_thuc` | 20 | 40% | T00234, T01072, T01041, T00893, T01895, T01863, T01449, T01443, T01842, T01868, T01470, T01987, T01835, T01114, T01235, T01454, T01614, T00904, T01478, T01078 |
| `ap_dung` | 7 | 14% | T01518, T01754, T01097, T01207, T01096, T01688, T00874 |
| `lam_bai` | 6 | 12% | T02025, T00763, T01495, T00850, T01579, T01386 |
| `dinh_huong_tom_tat` | 7 | 14% | T01906, T00092, T00714, T00404, T00727, T00381, T00344 |
| `ngoai_nhu_cau_hoc` | 8 | 16% | T00405, T00033, T00598, T00367, T01633, T00203, T00245, T02119 |
| `khong_ro` | 2 | 4% | T00286, T00732 |
| **Tổng** | **50** | **100%** | |

`khong_ro` là nhóm không xác định được nhu cầu, tương đương nhóm “khác/không rõ” ở đây: **2/50 = 4%**. Nhóm `ngoai_nhu_cau_hoc` được tách riêng vì nhận diện được mục đích ngoài học, không gộp vào nhóm không rõ.
