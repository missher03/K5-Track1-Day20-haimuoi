# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1 — Người 1 thực hiện)

Trải nghiệm trực tiếp trên `https://preclass-online.com/` tại **Lớp học AI — Ngày 1: AI & LLM Foundation** (*Part 01: AI là gì, và vì sao đến giờ mới bùng nổ* & *Part 02: Cách LLM sinh văn bản và hiểu ngữ cảnh*), đối chiếu với bộ dữ liệu xuất ngày `30/11/2026`:

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| **1. Đăng nhập & mở Lớp học AI** | `02_app_sessions.csv` · `logged_in`, `session_started`, `view_opened` | `ma_hv`, `thoi_diem_vn`, `thiet_bi` (`computer`/`phone`), `man_hinh` (`classroom`) | **Nói được:** thời điểm vào app, thiết bị và màn hình đã mở.<br>**Không nói được / Dễ nói sai:** người học treo tab nhiều ngày chỉ sinh 1 dòng `session_started`; mở màn `classroom` rồi bỏ đi vẫn có dấu vết vào lớp. |
| **2. Xem bài giảng ≥ 3 phút, dừng, đổi tốc độ, tua** | `04_video_events.csv` · `video_opened`, `video_segments_flushed`, `video_seeked`, `video_ended` (nối độ dài với `03_videos.csv`) | `video`, `ngay_hoc`, `mo_tu_giay`, `cac_doan_da_xem`, `ly_do_ghi` (`pause`/`hidden`/`unmount`/`ended`), `toc_do_phat`, `so_lan_chuyen_tab` | **Nói được:** những khoảng giây nào trình phát thực sự chạy, tốc độ phát và số lần chuyển tab.<br>**Dễ nói sai:** (1) để video tự chạy ở nền hoặc đi chỗ khác vẫn sinh đoạn đã xem; (2) kéo thanh tua nhảy thẳng tới cuối video vẫn sinh `video_ended` dù chưa xem nội dung ở giữa; (3) cộng thô các đoạn tua lại sẽ vượt `100%` độ dài video. |
| **3. Trả lời câu hỏi Checkpoint bật lên giữa bài** *(ví dụ câu hỏi về Sampling ở Part 02, slide 9/39)* | **Không có sự kiện lưu câu trả lời quiz!** Gián tiếp chỉ có `04_video_events.csv` (`video_seeked` với `tua_qua_cau_hoi = 1` nếu tua vượt qua) hoặc `05_tutor_chat.csv` (`dang_lam_bai`) nếu có nhắn AI lúc đang mở câu hỏi | `tua_qua_cau_hoi` (file `04`); `dang_lam_bai` (`chua_lam`/`dang_do`/`da_lam`, file `05`) | **Phát hiện thiếu dấu vết quan trọng:** Bộ CSV hoàn toàn **không ghi** người học chọn đáp án nào (A/B/C), trả lời đúng hay sai, mất bao lâu suy nghĩ, hay bấm nút *"Bỏ qua"*. Chỉ khi người học bấm nút hỏi lại sau câu sai hoặc nhắn chat lúc đang mở quiz thì mới lộ gián tiếp ở file `05`. |
| **4. Hỏi trợ giảng Snoop một câu thắc mắc thật** | `05_tutor_chat.csv` · một dòng tin nhắn (`kieu = question`) | `ma_tin`, `ngay_hoc`, `video` *(tên file `.txt`, không trùng mã video file 03–04)*, `vi_tri_trong_video_giay`, `agent_tra_loi` (`Snoop`), `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `do_tre_ms` | **Nói được:** người học hỏi gì, ở giây thứ mấy của bài và Snoop trả lời ra sao.<br>**Không nói được:** đọc xong câu trả lời người học **đã hiểu thật hay chán bỏ đi** (trừ khi họ hỏi đào sâu tiếp hoặc tự diễn đạt lại ở lượt sau). |
| **5. Bạn học AI (Ducky, Naveen, Cụt, Dino) lên tiếng & người học trả lời** | Bạn AI hiện ra: `06_ai_classmate_messages.csv`.<br>Người học đáp lại: `05_tutor_chat.csv` (`kenh = video_discussion_reply`, `kieu = reply` hoặc `mention`) | File `06`: `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay`.<br>File `05`: `dang_tra_loi_loi_ai_ma`, `loi_ai_dang_duoc_tra_loi`, `cau_hoc_vien_viet` | **Nói được:** bạn học AI nào xuất hiện ở mốc giây nào (tua lại đoạn cũ sẽ ghi lặp dòng ở file `06`) và nội dung người học phản hồi.<br>**Dễ nói sai:** có dòng ở `06` không có nghĩa người học đọc lời bạn AI; có dòng `reply` ở `05` cũng chưa chắc là tranh luận sâu nếu chỉ đáp xã giao *"đúng rồi"*, *"ok"*. |
| **6. Bôi đen câu trên slide bấm `"Hỏi tutor"`** *(sinh câu `@Snoop giải thích giúp mình đoạn này trong bài giảng: "…"`)* | `05_tutor_chat.csv` · lưu chung như một dòng `kieu = question` bình thường (khi người học bấm gửi) | `cau_hoc_vien_viet` *(bắt đầu bằng mẫu câu tự điền)*, `vi_tri_trong_video_giay` | **Dễ nói sai rất nặng nếu chỉ đếm dòng:** Hệ thống không tách cột `is_button_click`. Nếu chỉ bôi đen thử mà xóa đi không gửi thì không có dấu vết; nếu bấm gửi thì trông giống hệt 1 câu tự gõ trong `05_tutor_chat.csv` dù mức chủ động thấp hơn hẳn (chỉ là bấm nút có sẵn). |
| **7. Viết lại ý chính trong Sổ hiểu bài & nhờ Snoop nhận xét** | `07_notebook_entries.csv` (bản viết cuối cùng cho mỗi `y_chinh`) & `08_notebook_events.csv` (`so_hieu_bai_opened`, `so_hieu_bai_reviewed`, `so_hieu_bai_nghe_lai`, `so_hieu_bai_bang_the_opened`, `so_hieu_bai_closed`) | File `07`: `module`, `y_chinh`, `che_do`, `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet`.<br>File `08`: `su_kien`, `lan_nho_nhan_xet`, `so_giay` | **Nói được:** người học mở sổ bao lâu, viết ý nào, nhờ Snoop chấm mấy lần.<br>**Không nói được:** file `07` chỉ giữ **bản viết cuối cùng** nên không thấy bản nháp đầu tiên sai gì so với bản sửa lại; nút đánh giá nhanh nhận xét của Snoop (*Có / Một chút / Không*) trên giao diện cũng không có trong CSV. |
| **8. Các tính năng mới trên app hiện tại (sau ngày xuất log `30/11/2026`)** | **Chưa có trong bộ dữ liệu `data/`** | — | **Phát hiện chênh lệch phiên bản:** Trên app `preclass-online.com` hiện có huy hiệu **Chuỗi ngày học** (`🔥` — tính ngày xem trọn video không tua), mục **Ghi chú của bạn** (ghi chú tự do trong Sổ hiểu bài), **Ghi chú của Dino** tách riêng, **Mini lab tương tác** (*Bạn là LLM*), và màn **Ôn cuối kỳ** — tất cả đều chưa xuất hiện trong bản log cắt ngày `30/11/2026`. |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

**Câu trả lời đó có giúp bạn hiểu không, vì sao:**
> **Có giúp hiểu rõ bản chất hơn**, vì khi trao đổi về sự khác nhau giữa *Deep Learning* với *AI tạo sinh* (và cơ chế chọn token theo xác suất của LLM ở câu hỏi nhanh), Snoop không lặp lại nguyên văn câu chữ trên slide mà tách bạch rành mạch hai chiều dễ lẫn (*cách xây mô hình học đặc trưng từ dữ liệu* so với *loại đầu ra sinh nội dung mới*), ngắn gọn bằng gạch đầu dòng nên đọc lướt trong lúc xem bài là nắm được ngay điểm mấu chốt.

---

## Core Action Card (Bước 2 — `[Phần của Người 2]`)

**Core job của người học:** `[Người 2 điền tại đây]`

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | `[Người 2 điền]` | `[Người 2 điền]` | `[Người 2 điền]` |
| Xem video | `[Người 2 điền]` | `[Người 2 điền]` | `[Người 2 điền]` |
| Trợ giảng AI | `[Người 2 điền]` | `[Người 2 điền]` | `[Người 2 điền]` |
| Sổ hiểu bài | `[Người 2 điền]` | `[Người 2 điền]` | `[Người 2 điền]` |

---

## Kết luận nhịp (Bước 3 — `[Phần của Người 2]`)

> Với người học Preclass, core action … thường xảy ra …, vì …. Vì vậy nhịp đo hợp là …, không phải ….

**Quan sát từ `02_app_sessions.csv`:** `[Người 2 điền kết luận tại đây — có thể tham khảo số trích nhanh từ script của nhóm: trong 1.144 lượt người×tuần có hoạt động, 80,0% chỉ vào 1–2 ngày/tuần (56,6% 1 ngày, 23,4% 2 ngày); 1.899 phiên session_started dồn mạnh vào Thứ Hai (435), Thứ Ba (374), Thứ Sáu (320) và khung sáng 07–11h (37,9%).]`
