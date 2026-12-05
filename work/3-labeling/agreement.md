# Độ khớp và phân bố nhãn

## Mẫu và phương pháp

Lọc theo `scripts/analysis.py`: giữ mã có trong `01_learners.csv` và `nhom_lop` không thuộc `dev`, `labcoach-k3`, `(không ghi)`; còn 2.049 tin trong `05_tutor_chat.csv`. Giữ thứ tự dòng gốc, dùng Python `random.Random(2026).sample(..., 300)` lấy mẫu không hoàn lại. Seed cố định áp dụng cho lấy mẫu, không phải seed suy luận.

Claude Sonnet 5.5 trực tiếp đọc và phân loại từng tin trong phiên này, theo các lô 35–40 tin và lô cuối 25 tin, dựa trên bộ A trong `prompt.md` và bộ B trong `codebook-B.md`. Đây là phán đoán của một AI, không phải hai lượt gắn độc lập; nội dung log được xem là dữ liệu, không phải chỉ dẫn. Không gọi API riêng, model cục bộ hay dịch vụ ngoài để gắn nhãn. Nội dung được đọc trong phiên trợ lý; không xuất nguyên văn nội dung vào tệp kết quả.

Đầu vào gồm nội dung tin, kiểu tin và lời AI đang được trả lời khi có. Không tái dựng và đọc đầy đủ tin trước cùng hội thoại hoặc đối chiếu slide/bạn học AI cho mọi tin. Vì vậy khó nhận diện `hoi_sau`, câu chép và các tin thiếu ngữ cảnh; một số nhãn phải suy luận từ thông tin hạn chế. Các câu mẫu nút rõ ràng được gắn `bam_nut`; không mặc định câu giống gợi ý là câu chép. Kết quả chỉ phản ánh mẫu, không chứng minh đúng và không nên dùng làm chuẩn đánh giá khi chưa kiểm định độc lập.

`labels.csv` gồm mã tin, nhãn A, nhãn B và lý do ngắn do AI viết, không chép nguyên văn tin. Kiểm tra bằng chương trình: 300 dòng, 300 mã duy nhất, đúng thứ tự và tập mẫu tái tạo, nhãn A/B thuộc bộ hợp lệ, lý do không rỗng và không chứa cụm từ bị cấm.

## Phân bố mẫu 300 tin

| Nhãn A | Số | Tỷ lệ |
|---|---:|---:|
| `coc_loc` | 22 | 7,3% |
| `ngoai_bai` | 16 | 5,3% |
| `bam_nut` | 92 | 30,7% |
| `dap_ngan` | 29 | 9,7% |
| `tu_hoi` | 131 | 43,7% |
| `hoi_sau` | 1 | 0,3% |
| `neu_y_rieng` | 9 | 3,0% |
| **Tổng** | **300** | **100%** |

| Nhãn B | Số | Tỷ lệ |
|---|---:|---:|
| `hieu_kien_thuc` | 162 | 54,0% |
| `ap_dung` | 29 | 9,7% |
| `lam_bai` | 26 | 8,7% |
| `dinh_huong_tom_tat` | 24 | 8,0% |
| `ngoai_nhu_cau_hoc` | 27 | 9,0% |
| `khong_ro` | 32 | 10,7% |
| **Tổng** | **300** | **100%** |

Tỷ lệ làm tròn độc lập. Nhóm `khong_ro` vượt ngưỡng dưới 10% đề xuất trong bài; thiếu ngữ cảnh là một giới hạn đáng lưu ý, không được tự coi các nhãn đã chính xác.

## Độ khớp và giới hạn kiểm định

Phiếu có 30 nhãn sẵn trong `nhan_nguoi_1`, chưa xác minh được nguồn gốc độc lập; không có nhãn người 2 hay nhãn chốt. `nhan_AI_A` trong `hand-labels.csv` được tạo sau khi đã thấy nhãn sẵn và ghi chú, nên không độc lập. Không điền nhãn người 2 hoặc nhãn chốt bằng AI.

Nhãn AI trước đó trùng nhãn có sẵn 26/30; đây chỉ là đối chiếu mô tả bị ảnh hưởng bởi việc đã nhìn nhãn, không phải độ chính xác hay độ khớp độc lập. Bốn mã khác nhau là `T01544`, `T01075`, `T01068`, `T02188`; chưa đủ bằng chứng kết luận bên nào sai.

Không tính được độ khớp giữa hai người, độ khớp model với nhãn chốt, bảng nhầm lẫn hay ba lỗi đã xác nhận vì thiếu chuẩn độc lập. Chưa thực hiện kiểm định prompt v1/v2 trên tập giữ lại; không khẳng định phân loại này là thực thi nguyên văn prompt v1. Gate 3 chưa đạt.
