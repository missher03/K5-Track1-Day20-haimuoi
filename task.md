# Kế Hoạch & Phân Công Thực Chiến Lab 20 — Product Metrics (Preclass)

- **Câu hỏi trung tâm của Sếp:** *"Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?"*
- **Sản phẩm:** [preclass-online.com](https://preclass-online.com/)
- **Hình thức:** Làm theo cặp **2 người** (~3 giờ · 4 chặng · 4 Gate kiểm soát) + **Bảo vệ 5 phút**
- **Hạn nộp:** **23:59 Thứ Sáu, 04/12/2026** (Mỗi thành viên nộp **cùng 1 link** repo Public `K5-Track1-Day20-TênNhóm` lên LMS)
- **Thư mục làm việc trên máy:** `c:\Users\thanh\Documents\antigravity\quirky-maxwell\K5-Track1-Day20-Preclass`

---

## 1. Quy tắc sống còn (Bắt buộc nhớ suốt quá trình làm)

1. **Tuyệt đối KHÔNG sửa hay thêm file trong `data/`** — *ngoại lệ duy nhất:* điền 3 cột nhãn vào `data/hand_label_sheet.csv` lúc làm nháp ở Chặng 3 (lưu ý: trước khi `git push` lên GitHub Public, cần `git checkout -- data/hand_label_sheet.csv` để trả `data/` về nguyên trạng vì phiếu đó chứa nguyên văn chữ người học, và chỉ nộp bản sạch không chữ tại `work/3-labeling/hand-labels.csv`).
2. **Bảo mật dữ liệu người học:** Không đoán danh tính `ma_hv`. Không chép nguyên đoạn chữ dài của người học vào bất kỳ file nào trong `work/` hay `dashboard/` — **mọi trích dẫn phải dưới 20 chữ và dẫn bằng mã tin (`T...`)**.
3. **File nguồn Dashboard (`dashboard.html` / `.xlsx`):** Chỉ chứa **bảng số liệu đã tổng hợp** (theo ngày, theo nhóm...), tuyệt đối không nhúng CSV gốc hay log chat. Bắt buộc có ảnh chụp toàn trang `work/dashboard/dashboard.png`.
4. **Trọng tâm chấm điểm (100 điểm):** Không chấm việc ra số nhanh; chấm **lựa chọn ở 5 ngã rẽ** (có đủ số của cả 2 phương án + lý do) **(30đ)**, **Hiểu sản phẩm & Bộ metric (15đ)**, **Dashboard & Insight (15đ)**, **Gắn nhãn Chặng 3 (15đ)**, **Phân nhóm, Pro user & Trả lời sếp (10đ)**, và **Bảo vệ 5 phút — hỏi bất kỳ ai trong cặp (15đ)**.

---

## 2. Bảng Phân Công Tổng Thể Cho 2 Người

> **Nguyên tắc phối hợp:** Chia việc để chạy song song cho kịp 3 giờ, nhưng ở mỗi Gate hai người đều rà soát chéo để **cả hai đều nắm rõ từng con số đến từ file nào, cột nào, luật nào**.

| Giai đoạn | Thời lượng | Người 1 (Bạn) | Người 2 (Đồng đội) | Phần AI hỗ trợ (Antigravity) |
| :--- | :---: | :--- | :--- | :--- |
| **Bước 0 · Setup Repo** | 5' | Tạo repo GitHub từ Template `K5-Track1-Day20-TênNhóm` (Public), mời Người 2 làm Collaborator | Nhận lời mời Collaborator, clone repo, điền thông tin vào `work/TEAM.md` | Gắn remote `origin` từ thư mục local này và đồng bộ Git |
| **Chặng 1 · Hiểu sản phẩm** *(Gate 1 — ~30')* | 30' | • Tự trải nghiệm 6 bước trên `preclass-online.com` + chụp ảnh hỏi Snoop (`work/img/snoop-1.png`)<br>• **Chủ trì Bước 1:** Lập *Bản đồ dấu vết* (≥5 dòng, chỉ rõ chỗ thiếu dấu vết & chỗ dấu vết dễ nói sai) | • Tự trải nghiệm 6 bước trên tài khoản riêng<br>• **Chủ trì Bước 2 & 3:** Viết *Core Action Card* (Cả app + 3 tính năng) & *Kết luận nhịp tự nhiên* | Cùng kiểm tra trực tiếp trên trình duyệt `preclass-online.com`; trích xuất thống kê ngày/giờ học từ `02_app_sessions.csv` & `04_video_events.csv` để chứng minh nhịp tự nhiên |
| **Chặng 2 · Đo & Dashboard** *(Gate 2 — ~75')* | 75' | • Cùng chốt khung 6–8 Metric + 3 Giả thuyết<br>• **Chủ trì Ngã rẽ N1, N2, N3:** Lọc test/UAT (`01`), định nghĩa Active & khung thời gian (`02–08`), luật "Xem hết video" khử trùng đoạn tua (`03, 04`)<br>• **Kiểm tay 10 cặp `ma_hv × video`** | • Cùng chốt khung 6–8 Metric + 3 Giả thuyết<br>• **Chủ trì Ngã rẽ N4, N5:** Người dùng Sổ hiểu bài từ 17/11 (`07, 08`), luật "Quay lại" (`02, 04, 05`)<br>• **Kiểm AI (Bước 4):** Hỏi AI độc lập 2 câu & đối chiếu<br>• **Chủ trì 3 Insight** | Viết script Python tính chính xác số liệu **cả 2 phương án** cho N1→N5, xuất 10 ca kiểm tay để đối chiếu, dựng `work/dashboard/dashboard.html` (chỉ số tổng hợp) + chụp `dashboard.png` |
| **Chặng 3 · Gắn nhãn Chat** *(Gate 3 — ~45')* | 45' | • **Độc lập (không AI):** Tự gắn 30 tin vào cột `nhan_nguoi_1`<br>• Cùng Người 2 đối chiếu & chốt `nhan_chot`<br>• **Chủ trì Bước 4–6:** Viết Prompt v1 → chấm trên 30 tin, chia 15/15 sửa thành Prompt v2, lập Confusion Matrix, mổ xẻ 3 tin sai | • **Độc lập (không AI):** Tự gắn 30 tin vào cột `nhan_nguoi_2`<br>• Cùng Người 1 đối chiếu & chốt `nhan_chot`<br>• **Chủ trì Bước 3 & 7:** Đọc 50 tin thật, thiết kế **Bộ nhãn B (5–8 nhãn nhu cầu)** vào `codebook-B.md` & đọc phân bố kết quả | Lấy mẫu ngẫu nhiên 50 tin (cho Bộ B) và 300 tin có seed cố định; chạy gắn nhãn bằng model cho 30 tin (v1 & v2) và 300 tin; tính độ khớp, Confusion Matrix, xuất `labels.csv` & `hand-labels.csv` sạch |
| **Chặng 4 · Phân nhóm & Trả lời Sếp** *(Gate 4 — ~30')* | 30' | • **Chủ trì Bước 1:** Phân nhóm theo số đếm hành vi + cập nhật Phần C lên Dashboard<br>• **Đọc sâu Pro User #1 & #2** (gắn nhãn A toàn bộ tin + chấm 5 câu AI trả lời/người) | • Rà soát ngưỡng phân nhóm & kiểm tra không lọt tài khoản test/UAT<br>• **Đọc sâu Pro User #3 & #4** (gắn nhãn A toàn bộ tin + chấm 5 câu AI trả lời/người)<br>• **Chủ trì Bước 3:** Soạn mục *"Trả lời sếp"* (≤1 trang) & hoàn thiện `AI_SUPPORT_LOG.md` | Lọc hồ sơ trọn vẹn (video + chat + sổ) của 4 Pro User để hai bạn đọc nhanh; gắn nhãn A cho tin của 4 Pro User; hoàn thiện Phần C Dashboard & chụp lại `dashboard.png` bản cuối |
| **Bước 5 · Rà soát & Bảo vệ** | 10' | Rà soát 8 câu tự soi (mục 1→4) + tập trả lời nhanh câu hỏi bảo vệ về N1–N3 & Model Labeling | Rà soát 8 câu tự soi (mục 5→8) + tập trả lời nhanh câu hỏi bảo vệ về N4–N5, Sổ hiểu bài & Trả lời sếp | Quét tự động toàn bộ `work/` đảm bảo 0 lỗi lộ chữ >20 từ, `data/` nguyên vẹn 100%, tạo bản tóm tắt "Phao Bảo Vệ 5 Phút" cho 2 người |

---

## 3. Checklist Chi Tiết Từng Bước (Làm tới đâu tích `[x]` tới đó)

### Khởi động · Thiết lập Repo & Nhóm (5 phút)
- [ ] **Người 1:** Vào `https://github.com/VinUni-AI20k/K5-Track1-Day20-Product-Metrics-Lab` → bấm **Use this template** → tạo repo Public tên `K5-Track1-Day20-TênNhóm` (không dấu, không cách).
- [ ] **Người 1:** Vào `Settings → Collaborators` mời tài khoản GitHub của **Người 2**.
- [ ] **Cả hai:** Điền đầy đủ họ tên, GitHub và phân vai vào `work/TEAM.md`.

---

### Chặng 1 · Hiểu sản phẩm (~30 phút) → File đích: `work/1-product.md`
- [ ] **1.1. Dùng thử thật trên `preclass-online.com` (Cả Người 1 & Người 2 tự làm trên máy mình):**
  - [ ] Vào **Lớp học AI**, chọn 1 module, xem video ≥ 3 phút.
  - [ ] Trả lời 1 câu hỏi bật lên giữa video (nếu có).
  - [ ] Hỏi trợ giảng **Snoop** 1 câu thắc mắc thật → **Chụp màn hình câu hỏi + câu trả lời** lưu vào `work/img/snoop-1.png` và viết 1 câu nhận xét câu trả lời có giúp hiểu bài không, vì sao.
  - [ ] Đợi 1 bạn học AI (*Ducky, Naveen, Cụt, Dino*) lên tiếng và trả lời bạn ấy 1 câu.
  - [ ] Nếu bài dạng slide: bôi đen câu gợi ý trên slide bấm hỏi để xem câu tự điền (*"giải thích giúp mình đoạn này trong bài giảng: …"*).
  - [ ] Mở tab **Sổ hiểu bài**, tự viết lại 1 ý chính bằng lời mình và bấm nhờ Snoop nhận xét.
- [ ] **1.2. Lập Bản đồ dấu vết (Người 1 chính, ≥ 5 dòng):**
  - [ ] Đối chiếu từng thao tác vừa làm với `docs/data-dictionary.md` (ghi rõ file, `su_kien`, cột quan trọng).
  - [ ] Chỉ rõ **thao tác KHÔNG để lại dấu vết** trong bộ data xuất 30/11 (ví dụ: trả lời đúng/sai quiz giữa video — file `04` chỉ ghi `tua_qua_cau_hoi` khi tua chứ không lưu đáp án quiz; hoặc các tính năng mới trên app sau 30/11 như chuỗi ngày học / ghi chú tự do).
  - [ ] Chỉ rõ **dấu vết có thể nói sai sự thật** (ví dụ: `video_ended` hoặc `cac_doan_da_xem` ghi phát video nhưng người học mở tab khác / tua tới cuối; gửi tin chat trong `05` nhưng là tin bấm nút tự điền).
- [ ] **1.3. Điền Core Action Card (Người 2 chính):**
  - [ ] Viết rõ **Core job** của người học trước buổi lớp.
  - [ ] Điền đủ 4 hàng: **Cả Preclass**, **Xem video**, **Trợ giảng AI**, **Sổ hiểu bài** (mỗi hàng đủ: *Ai · Làm gì · Với cái gì · Thế nào là xong*, *Core value event*, và *Vì sao mở video / nhắn AI đơn thuần chỉ là thao tác output chứ chưa phải giá trị*).
- [ ] **1.4. Kết luận Nhịp tự nhiên + Quan sát từ Data (Người 2 viết, Người 1 + AI trích số):**
  - [ ] Hoàn thiện câu kết luận nhịp đo (theo buổi học / đợt học trong tuần thay vì DAU hàng ngày).
  - [ ] Đính kèm thống kê thực tế từ `02_app_sessions.csv` và `04_video_events.csv` (phân bố lượt học theo thứ trong tuần, khung giờ cao điểm trước buổi học, thời điểm xem `ngay_hoc` N).
- [ ] **🚪 Kiểm tra GATE 1:** Đủ ≥5 dòng dấu vết + ảnh chụp Snoop + chỗ thiếu/sai dấu vết + Core Action rõ quy tắc "xong" + Kết luận nhịp có số từ data.

---

### Chặng 2 · Đo và dựng Dashboard (~75 phút) → File đích: `work/2-metrics-dashboard.md` & `work/dashboard/`
- [ ] **2.1. Thiết kế Bộ 6–8 Metric & 3 Giả thuyết (Cả hai cùng chốt):**
  - [ ] Viết công thức **Activation**: *Sự kiện bắt đầu* (không dùng `ngay_tao_tai_khoan` vì tạo hàng loạt 10/09 & 05/11!) · *Sự kiện activation* · *Khung thời gian*.
  - [ ] Viết định nghĩa **Retention đủ 6 thành phần**: *Ai · Mốc bắt đầu · Hành vi quay lại · Nhịp · Kỳ đo · Mẫu số*.
  - [ ] Chọn rõ: **North Star Metric (Outcome)** · **Chỉ báo sớm (Leading)** · **Chỉ số canh chừng (Guardrail)**.
  - [ ] Lập bảng 6–8 Metric (ghi rõ file, cột, Output hay Outcome, phủ đủ cả 3 tính năng Video, Trợ giảng AI, Sổ hiểu bài).
  - [ ] Viết **3 Giả thuyết** dạng *"Người học ... thì ... nhiều hơn, vì ..."* để kiểm chứng ở bước sau và Chặng 3–4.
- [ ] **2.2. Làm sạch Data & Giải quyết 5 Ngã rẽ (Tính đủ số CẢ HAI phương án cho mỗi ngã rẽ):**
  - [ ] **N1 — Lọc tài khoản (Người 1):** Xác định các `nhom_lop` test/UAT/nội bộ/hỗ trợ và hành vi thử hệ thống trong `01_learners.csv` + `05_tutor_chat.csv`; xử lý nhóm `(không ghi)`; ghi rõ số lượng bị lọc và mức thay đổi của các chỉ số chính.
  - [ ] **N2 — Ai là người hoạt động & Khung thời gian (Người 1):** Xử lý lệch ngày bắt đầu ghi giữa các file (`05` từ 16/09, `02` từ 25/09, `04` từ 06/10, `06` từ 07/10, `08` từ 17/11) và trường hợp có chat nhưng không có session.
  - [ ] **N3 — Thế nào là "Xem hết video" (Người 1):** Định nghĩa đơn vị (`ma_hv × video` vs. mỗi lần mở), khử trùng các đoạn tua lại trong `cac_doan_da_xem` chia cho `do_dai_giay` (lưu ý 6 video trống độ dài ở `03_videos.csv`) đối chiếu với dùng sự kiện `video_ended` (kiểm tra xem tua thẳng tới cuối có bắn `video_ended` không!).
  - [ ] **N4 — Ai là người dùng Sổ hiểu bài & Mẫu số (Người 2):** So sánh *mở sổ (`08`)* vs. *viết ≥1 ý (`07`)*; chọn mẫu số công bằng (*người hoạt động từ 17/11/2026* vs. *toàn bộ người hoạt động*).
  - [ ] **N5 — Thế nào là "Quay lại" (Người 2):** So sánh đếm số `session_started` (cẩn thận bẫy treo tab nhiều ngày) vs. đếm số ngày/đợt học khác nhau có sự kiện học thật.
- [ ] **2.3. Kiểm tay & Kiểm AI:**
  - [ ] **Kiểm tay (Người 1):** Lấy ngẫu nhiên 10 cặp `ma_hv × video`, đọc từng dòng log trong `04_video_events.csv`, tự kết luận tay và đếm tỷ lệ khớp `.../10` với luật code.
  - [ ] **Kiểm AI (Người 2):** Đưa data hỏi AI 2 câu (*"Bao nhiêu % người học xem hết video?"*, *"Bao nhiêu % người học dùng trợ giảng AI?"*), dán nguyên văn câu trả lời vào `work/2-metrics-dashboard.md` và phân tích chỗ AI làm sai/bỏ sót ngã rẽ.
- [ ] **2.4. Dựng Dashboard (Phần A & B) + 3 Insight (Người 2 viết, Người 1 + AI dựng biểu đồ):**
  - [ ] **Phần A (Tổng quan cho Sếp — tối đa 6 thẻ KPI):** Có ít nhất 1 thẻ Outcome; mỗi thẻ ghi rõ định nghĩa 1 dòng, mẫu số và mốc so sánh.
  - [ ] **Phần B (Theo 3 tính năng):** (1) Đường cong giữ chân người xem theo % thời lượng video (`0–100%`), (2) Biểu đồ phân tán vị trí đặt câu hỏi cho AI theo mốc video/ngày học, (3) Phễu/xu hướng dùng Sổ hiểu bài theo ngày từ `17/11` (mở sổ → viết ý → sửa lại sau nhận xét).
  - [ ] Viết **3 Insight** (mỗi insight đủ: *Điều thấy có số* · *Giả thuyết lý giải* · *Hành động/kiểm chứng tiếp theo*; ít nhất 1 insight kiểm định giả thuyết ở Bước 1).
- [ ] **🚪 Kiểm tra GATE 2:** Đủ bảng metric + retention 6 phần + 3 giả thuyết + lọc test/UAT + 5 ngã rẽ có số 2 phương án + kiểm tay 10 dòng + đối chiếu AI + Dashboard A/B có mẫu số + 3 insight.

---

### Chặng 3 · Gắn nhãn Log Chat bằng Model (~45 phút) → Thư mục đích: `work/3-labeling/`
- [ ] **3.1. Gắn tay 30 tin — BẮT BUỘC KHÔNG DÙNG AI (15 phút đầu, Cả hai làm độc lập):**
  - [ ] **Người 1** tự đọc 30 tin trong `data/hand_label_sheet.csv` và điền cột `nhan_nguoi_1` theo đúng 7 nhãn Bộ A (`coc_loc`, `ngoai_bai`, `bam_nut`, `dap_ngan`, `tu_hoi`, `hoi_sau`, `neu_y_rieng`) và 11 luật phân xử.
  - [ ] **Người 2** tự đọc độc lập (không nhìn bài Người 1) và điền cột `nhan_nguoi_2`.
  - [ ] **Cả hai đối chiếu:** Tính độ khớp `Người 1 vs. Người 2 (.../30)`, thảo luận từng câu lệch để chốt cột `nhan_chot` và `ghi_chu`, sau đó xuất bản sạch (chỉ mã tin + nhãn, **không có chữ học viên**) vào `work/3-labeling/hand-labels.csv`.
- [ ] **3.2. Thiết kế Bộ nhãn B — Nhu cầu người học (Người 2 chính):**
  - [ ] Lấy ngẫu nhiên 50 tin (sau khi lọc test/UAT), đọc và gom thành **5–8 nhãn nhu cầu nội dung** (loại trừ nhau, nhãn `"khac"` < 10%).
  - [ ] Ghi vào `work/3-labeling/codebook-B.md`: mỗi nhãn có tên ngắn, định nghĩa 1 câu, **2 mã tin ví dụ (`T...`)**, và 1 trường hợp dễ nhầm.
- [ ] **3.3. Viết Prompt v1 & v2, Đo độ khớp & Chạy Model 300 tin (Người 1 chính + AI thực thi):**
  - [ ] Viết **Prompt v1** (đủ vai trò, codebook A + B, ngữ cảnh lời AI / tin trước, định dạng CSV cố định, và **câu chặn Prompt Injection**).
  - [ ] Chạy Model với Prompt v1 trên 30 tin phiếu tay → tính độ khớp với `nhan_chot`, lập **Bảng nhầm lẫn (Confusion Matrix)** và chỉ ra **3 tin model gắn sai** kèm nguyên nhân.
  - [ ] **Sửa Prompt 1 vòng chuẩn khoa học:** Chỉ nhìn lỗi ở **15 tin đầu (tập dev)** để sửa thành **Prompt v2**, rồi chấm độc lập trên **15 tin sau (tập test)** xem độ khớp tăng/giảm thế nào → lưu cả 2 bản vào `work/3-labeling/prompt.md` và kết quả vào `work/3-labeling/agreement.md`.
  - [ ] Chạy Model (Prompt tốt nhất) trên **mẫu ngẫu nhiên 300 tin** (sau lọc test/UAT, ghi rõ random seed và tên model) → lưu kết quả sạch (`ma_tin,nhan_A,nhan_B,ly_do_ngan`, không chép chữ học viên) vào `work/3-labeling/labels.csv`.
  - [ ] Bổ sung phân bố nhãn A/B, cập nhật biểu đồ Trợ giảng AI trên Dashboard (ghi rõ thẻ dùng AI có tính `bam_nut` và `coc_loc` không) và kiểm chứng giả thuyết Chặng 2.
- [ ] **🚪 Kiểm tra GATE 3:** Có 30 nhãn tay của cả 2 người + độ khớp người–người; Bộ B đủ 5–8 nhãn (2 ví dụ + 1 dễ nhầm); độ khớp v1 & v2 chia tập đàng hoàng + bảng nhầm lẫn + 3 tin sai; `labels.csv` 300 tin sạch không chứa chữ người học.

---

### Chặng 4 · Phân nhóm, Pro User & Trả lời Sếp (~30 phút) → File đích: `work/4-segments.md` & `dashboard.png`
- [ ] **4.1. Phân nhóm người dùng theo hành vi (Người 1 chính):**
  - [ ] Chia người dùng hoạt động (đã lọc sạch test/UAT) theo 2–3 trục số đếm hành vi (ví dụ: *Ghé qua* · *Học đều* · *Học chủ động / Pro user* — chú ý tách tin tự viết khỏi `bam_nut` và tránh lỗi suy luận vòng lặp!).
  - [ ] Tính số người, `% trên người hoạt động`, lập bảng so sánh cách dùng cả 3 tính năng giữa các nhóm, và vẽ **Phần C** lên Dashboard → xuất ảnh hoàn chỉnh `work/dashboard/dashboard.png`.
- [ ] **4.2. Đào sâu 4 Pro User (Chia đôi: Người 1 đọc 2 người, Người 2 đọc 2 người):**
  - [ ] Kiểm tra kỹ `nhom_lop` của cả 4 người để chắc chắn 100% là học viên thật.
  - [ ] **Người 1** đọc toàn bộ log video (`04`), chat (`05` — gắn nhãn A toàn bộ tin), sổ (`07, 08`) và **tự chấm 5 câu trả lời của AI** cho **Pro User #1 & #2**.
  - [ ] **Người 2** thực hiện tương tự cho **Pro User #3 & #4**.
  - [ ] Kết luận rõ: nhóm Pro User **học sâu thật** (nhiều `hoi_sau`, `neu_y_rieng`) hay chỉ nhắn nhiều? So sánh điểm khác biệt với số đông và cách thiết kế sản phẩm để lan tỏa hành vi đó.
  - [ ] Viết **2 Insight về Pro User** (mỗi insight dẫn chứng ≥ 2 mã tin `T...` từ ≥ 2 người khác nhau, trích dẫn < 20 chữ), **1 Đề xuất sản phẩm**, và **1 Sự kiện tracking còn thiếu**.
- [ ] **4.3. Trả lời Sếp & Hoàn thiện Nhật ký AI (Người 2 soạn chính, Cả hai chốt):**
  - [ ] Viết mục **"Trả lời sếp"** (≤ 1 trang cuối `work/4-segments.md`):
    1. **Kết luận 1 câu** (*Có / Không / Chưa đủ chứng cứ* cho từng vế câu hỏi của sếp).
    2. **3 con số chứng minh** (kèm định nghĩa rõ ràng và mẫu số).
    3. **1 đề xuất trọng tâm** cho đội sản phẩm.
    4. **1 điều tracking còn thiếu** khiến chưa kết luận chắc chắn 100% được.
  - [ ] Điền đầy đủ `work/AI_SUPPORT_LOG.md` cho cả 4 chặng (dùng AI làm gì, AI sai/hời hợt ở đâu, nhóm tự sửa/quyết lại điều gì).
- [ ] **🚪 Kiểm tra GATE 4:** Định nghĩa nhóm tính được + bảng so 3 tính năng + kiểm sạch test/UAT + gắn nhãn A toàn bộ tin 4 pro user + chấm 5 câu AI/người + 2 insight có mã tin ≥2 người + Trả lời sếp đủ 4 mục.

---

### Bước Cuối · Rà soát 8 Câu Tự Soi, Push GitHub & Nộp Bài (10 phút)
- [ ] **1.** Đã lọc tài khoản test, UAT, nội bộ và ghi rõ lọc dựa vào đâu?
- [ ] **2.** Mọi tỷ lệ `%` trên dashboard đều ghi rõ mẫu số?
- [ ] **3.** Tử số và mẫu số của mỗi tỷ lệ cùng nhóm người, cùng khoảng thời gian?
- [ ] **4.** Luật "xem hết" đã kiểm tay 10 ca và không cộng trùng đoạn xem lại?
- [ ] **5.** Tin do bấm nút (`bam_nut`) đã tách khỏi tin người học tự viết?
- [ ] **6.** Nhãn model đã so với nhãn tay, có độ khớp trước/sau sửa prompt?
- [ ] **7.** Mỗi insight đều có con số và mã dẫn chứng (`T...` / `ma_hv`)?
- [ ] **8.** Không sửa file nào trong `data/` (đã hoàn trả `data/hand_label_sheet.csv` sạch trước khi push) và không file nào trong `work/` hay `dashboard/` chứa chữ dài (>20 từ) của người học?
- [ ] **Nộp bài:** Push toàn bộ lên repo Public `K5-Track1-Day20-TênNhóm` và **cả 2 thành viên cùng nộp link repo đó** lên LMS trước **23:59 ngày 04/12/2026**.
