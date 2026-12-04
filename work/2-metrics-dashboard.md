# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1 — Đề xuất khung của Người 1 để chốt chung cùng Người 2)

*(Tất cả metric dưới đây tính trên tập **2.036 tài khoản học viên chính thức** sau khi lọc theo Ngã rẽ N1, và nêu rõ mẫu số tương ứng).*

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **North Star · Tỷ lệ người học hoàn thành bài chuẩn bị có chiều sâu** | % người học hoạt động hoàn tất ≥ 1 video đạt độ phủ thực tế `≥ 80%` **kèm** ít nhất 1 hành vi tiêu hóa kiến thức (gửi ≥ 1 tin tự viết cho AI về bài học **hoặc** viết ≥ 1 ý chính trong Sổ hiểu bài). | `03` (`do_dai_giay`), `04` (`cac_doan_da_xem`), `05` (`cau_hoc_vien_viet` loại mẫu bấm nút), `07` (`hoc_vien_viet`) | **Outcome (Proxy gần nhất với hiểu bài)** | Bám sát câu hỏi của sếp: người học không chỉ bật video cho chạy hết mà thực sự xem nội dung và xử lý lại kiến thức trước buổi lớp. |
| 2 | **Activation Rate (7 ngày đầu từ lần đầu mở app)** | % người học có phát sinh hoạt động đạt được giá trị cốt lõi lần đầu (xem thực chất `≥ 80%` ít nhất 1 video bài giảng **hoặc** viết ≥ 1 mục Sổ hiểu bài) trong vòng 7 ngày kể từ ngày đầu tiên họ có dấu vết trên hệ thống. | `02, 04, 05, 07, 08` (tìm `min(thoi_diem_vn)` làm mốc bắt đầu cá nhân); `03, 04` (`cac_doan_da_xem`), `07` (`tao_luc_vn`) | **Outcome (Trải nghiệm giá trị lần đầu)** | Không dùng `ngay_tao_tai_khoan` vì tài khoản tạo hàng loạt ngày `10/09` và `05/11`; đo xem người mới vào có chạm tới giá trị thật ngay tuần đầu không. |
| 3 | **Engagement (Độ sâu Video) · Tỷ lệ cặp `người × video` xem thực chất (`≥ 80%`)** | Số cặp `(ma_hv, video)` có tổng thời lượng phát đã khử trùng lặp `≥ 80%` `do_dai_giay` chia cho tổng số cặp `(ma_hv, video)` hợp lệ đã mở (`2.095 / 4.931 = 42,49%`). | `03_videos.csv` (`video`, `do_dai_giay`), `04_video_events.csv` (`ma_hv`, `video`, `cac_doan_da_xem`) | **Chỉ báo sớm (Leading / Behavioral Outcome)** | Phản ánh mức độ học thật của tính năng cốt lõi **Xem video**, loại bỏ nhiễu do tua nhảy cóc hoặc mở video rồi đóng ngay. |
| 4 | **Engagement (Trợ giảng AI) · Tỷ lệ người học chủ động tự đặt câu hỏi / phản hồi AI** | % người học hoạt động có gửi ≥ 1 tin nhắn **tự viết** cho Snoop hoặc bạn học AI (loại trừ câu tự điền do bấm nút bôi đen slide / hỏi câu sai). | `05_tutor_chat.csv` (`ma_hv`, `cau_hoc_vien_viet`, `kieu`) chia cho tổng người học hoạt động (`674`) | **Output chất lượng (Chuyển sang Outcome khi gắn nhãn A ở Chặng 3)** | Tách bạch người thực sự chủ động hỏi AI khỏi người chỉ bấm nút gợi ý có sẵn (`bam_nut`). |
| 5 | **Adoption & Độ sâu Sổ hiểu bài (từ `17/11/2026`)** | Tỷ lệ người học hoạt động từ `17/11` có **viết ≥ 1 ý chính bằng lời mình** (`25 / 314 = 7,96%`), kèm tỷ lệ sửa/nhờ Snoop nhận xét từ 2 lần trở lên (`16 / 25 = 64,0%` người viết). | `07_notebook_entries.csv` (`ma_hv`, `so_lan_nho_nhan_xet`), mẫu số từ `02, 04, 05, 07, 08` có `thoi_diem_vn ≥ 2026-11-17` | **Outcome (Tự diễn đạt & sửa lại hiểu bài)** | Công bằng với tính năng mới ra mắt `17/11`; viết lại bằng lời mình và sửa theo góp ý là bằng chứng trực tiếp nhất của việc hiểu bài. |
| 6 | **Weekly Retention (W1 — Quay lại ở tuần kế tiếp)** | % người học đã bắt đầu học (trước `16/11` để đủ cửa sổ quan sát) có quay lại thực hiện ít nhất 1 hoạt động học tập ở tuần lịch kế tiếp (`216 / 600 = 36,00%`). | `02, 04, 05, 07, 08` (`ma_hv`, ngày/tuần của `thoi_diem_vn`) | **Outcome (Duy trì thói quen chuẩn bị bài)** | Khớp với nhịp tự nhiên theo tuần học ở Chặng 1 thay vì dùng D1 Retention theo ngày. |
| 7 | **Chỉ số canh chừng (Guardrail) · Tỷ lệ tin nhắn AI bị phụ thuộc nút bấm thụ động hoặc hỏi lặp cùng câu** | (a) % tin chat chỉ là câu bấm nút tự điền (`bam_nut`) trên tổng tin chat, và (b) % lượt hỏi đang làm bài có `lan_hoi_thu_ve_cung_cau ≥ 2` (AI giải thích lần 1 chưa giúp người học thông suốt). | `05_tutor_chat.csv` (`cau_hoc_vien_viet`, `lan_hoi_thu_ve_cung_cau`, `do_tre_ms`) | **Guardrail (Canh chừng chất lượng)** | Ngăn đội sản phẩm "gian lận" đẩy số lượng tin chat bằng cách chèn thật nhiều nút bấm tự động hoặc để AI trả lời vòng vo khiến người học phải hỏi lại. |

**Activation:** `Sự kiện bắt đầu: Lần đầu tiên học viên phát sinh dấu vết học tập thực tế trên hệ thống (02/04/05/07/08)` · `Sự kiện activation: Hoàn thành xem thực chất (≥ 80% thời lượng không trùng) ít nhất 1 video bài giảng HOẶC viết ít nhất 1 ý chính trong Sổ hiểu bài` · `Khung thời gian: Trong vòng 7 ngày đầu kể từ sự kiện bắt đầu`.

**Retention (6 thành phần):**
1. **Ai:** Học viên thuộc 6 nhóm lớp chính thức (đã lọc `dev`, `labcoach-k3`, `(không ghi)`) có ngày hoạt động đầu tiên `≤ 16/11/2026` (để đủ tối thiểu 2 tuần quan sát trước ngày chốt sổ `30/11/2026`, `N = 600`).
2. **Mốc bắt đầu:** Tuần lịch đầu tiên (`Week 0`) mà học viên phát sinh hoạt động trên Preclass (không dùng `ngay_tao_tai_khoan`).
3. **Hành vi tính là quay lại:** Thực hiện ít nhất 1 hành vi học tập chủ động (mở/xem video bài giảng ở `04`, gửi tin trao đổi ở `05`, hoặc thao tác Sổ hiểu bài ở `07–08`, hoặc mở phiên học mới ở `02`).
4. **Nhịp:** Theo tuần học (`ISO Week`), khớp với nhịp chuẩn bị trước buổi học của khoá.
5. **Kỳ đo:** Kỳ 1 (`Week 1` — tuần lịch kế tiếp ngay sau `Week 0`).
6. **Mẫu số:** Tổng số học viên chính thức bắt đầu hoạt động từ ngày `16/11/2026` trở về trước (`600` học viên; kết quả `W1 = 216 / 600 = 36,00%`).

**North Star:** `Tỷ lệ người học hoàn thành bài chuẩn bị có chiều sâu` · **Chỉ báo sớm:** `Tỷ lệ cặp người × video xem thực chất ≥ 80%` · **Chỉ số canh chừng:** `Tỷ lệ tin nhắn phụ thuộc nút bấm thụ động & tỷ lệ phải hỏi lặp lại cùng một câu (lan_hoi_thu_ve_cung_cau ≥ 2)`.

## Ba giả thuyết (Đề xuất kiểm chứng chung hai người)
1. **Giả thuyết 1 (Về Trợ giảng AI — kiểm ở Chặng 3):** Người học gửi nhiều tin cho trợ giảng AI chưa chắc đã học sâu: chúng tôi giả thuyết **ít nhất 25–35% tổng lượng tin chat thực chất là tin bấm nút tự điền (`bam_nut`) hoặc câu trả lời ngắn/cộc lốc**, vì giao diện đặt sẵn nút hỏi nhanh trên slide và ngay sau câu quiz sai rất dễ bấm.
2. **Giả thuyết 2 (Về mối liên hệ Chủ động AI ↔ Xem hết video — kiểm ở Chặng 4):** Người học **tự gõ câu hỏi chủ động cho AI hoặc viết Sổ hiểu bài** thì có **tỷ lệ xem hoàn thành video (`≥ 80%`) cao gấp ít nhất 1,5 lần** nhóm chỉ xem thụ động, vì việc đặt câu hỏi giúp họ tháo gỡ ngay chỗ vướng thay vì bỏ ngang bài giảng.
3. **Giả thuyết 3 (Về Sổ hiểu bài — kiểm ở Chặng 2 & 4):** Sau khi ra mắt ngày `17/11/2026`, nhiều người học tò mò bấm mở tab **Sổ hiểu bài** nhưng **dưới 25% số người mở sổ thực sự viết ý chính bằng lời mình**, vì việc tự tóm tắt tốn công tư duy hơn nhiều so với xem video hoặc bấm hỏi nhanh.

---

## Lọc tài khoản (Bước 2 — Người 1 thực hiện)

Kiểm tra toàn bộ `2.115` dòng trong `01_learners.csv` kết hợp đối chiếu chéo hành vi trên `02`–`08`, chúng tôi phát hiện:

1. **Các nhóm tài khoản KHÔNG phải lớp học chính thức (tổng cộng `79` tài khoản cần lọc bỏ):**
   * **`dev` (`5` tài khoản, tạo ngày `10/09` và `14/09`):** Đội kỹ thuật nội bộ kiểm thử hệ thống. Tuy chỉ có 3 tài khoản hoạt động nhưng tạo tới **`134` tin chat (6,1% toàn bộ file 05)** và **`1.278` dòng sự kiện video**. Đặc biệt, tài khoản **`HV11B9E8` (`dev`) đứng Top #1 nhắn tin nhiều nhất toàn hệ thống (`81` tin, `128` dòng phiên)** với các tin thử nghiệm điển hình như `T00001` (*"hi"*), `T00003` (câu hỏi chính trị ngoài bài để test guardrail); và **`HV3A97C8` (`dev`) đứng Top #4 (`53` tin, `873` dòng video)**. Nếu quên lọc nhóm `dev`, "pro user số 1" của sản phẩm chính là kỹ sư của đội!
   * **`labcoach-k3` (`21` tài khoản, tạo ngày `10/09`):** Tài khoản của đội ngũ trợ giảng/hỗ trợ lớp (Lab Coach), không phải học viên mục tiêu (hiện có `0` sự kiện hoạt động nhưng làm phình mẫu số tổng tài khoản nếu giữ lại).
   * **`(không ghi)` (`53` tài khoản không gắn lớp, cột `khoa` trống):** Tạo rải rác ngoài 2 đợt nhập danh sách lớp chuẩn (`47` tài khoản ngày `15/09`, `2` ngày `13/10`, `1` ngày `12/09`, và `3` tài khoản tạo lẻ đúng các ngày test tính năng mới `17/11`, `26/11`, `29/11`). Kiểm tra log hành vi của `9` tài khoản hoạt động trong nhóm này thấy rõ dấu hiệu **tài khoản UAT / nội bộ dùng thử**: ví dụ `HV730E6C` và `HV5C2EE7` (tạo cùng ngày `13/10`) nhắn hỏi kiểu nội bộ ở `T00515`, `T00523`, `T00524` (*"slide này ai làm"*, hỏi tên giảng viên soạn slide), còn `HVA13D3D` tạo đúng ngày ra mắt Sổ hiểu bài `17/11` và tạo 1 bản ghi sổ rỗng (`hoc_vien_viet = ""`). Vì vậy chúng tôi **loại bỏ cả nhóm `(không ghi)`** để giữ tập dữ liệu thuần học viên.
2. **Về các câu thử phá / Prompt Injection nằm trong lớp thật (`3A`, `3B`, `AI20K Level 3-4`):**
   * Có một số học viên lớp thật (như `HVEDABCD` lớp `3B` ở `T00027`, `HV669A20` lớp `3A` ở `T00158`, `HVFF9D40` lớp `AI20K Level 3-4` ở `T01977`) gõ câu bảo AI bỏ qua hướng dẫn hoặc in system prompt. Đây **là học viên thật đang tò mò thử sức bền của AI ngay trong môn học về AI/Prompting**, nên chúng tôi **GIỮ tài khoản** của họ trong tập học viên và xử lý các tin nhắn đó bằng nhãn `ngoai_bai` ở Chặng 3.
3. **Phát hiện quan trọng về tài khoản nhập sẵn nhưng chưa kích hoạt:**
   * Còn lại **`2.036` tài khoản học viên thuộc 6 nhóm lớp chính thức** (`AI20K Level 3-4`: 721; `AI20K Level 2`: 362; `3A`: 329; `3B`: 328; `2A`: 148; `2B`: 148 — được tạo hàng loạt vào đúng 2 ngày `10/09/2026` và `05/11/2026`).
   * Trong đó có **`1.362 / 2.036` tài khoản (`66,9%`) chưa từng có bất kỳ dấu vết nào**; riêng hai lớp **`2A` (`0/148` hoạt động — `0,0%`)** và **`2B` (`1/148` hoạt động — `0,7%`)**, cùng **`AI20K Level 2` (`17/362` — `4,7%`)** gần như không sử dụng nền tảng. Do đó, mọi tỷ lệ hành vi bên trong sản phẩm bắt buộc phải chia cho **Người học hoạt động (`674`)** thay vì chia thô cho `2.115` tài khoản!
4. **Mức thay đổi của các con số chính sau khi lọc (`2.115` → `2.036` tài khoản):**
   * Tổng tài khoản giảm **`-79` (`-3,74%`)**; người có hoạt động giảm từ **`686` → `674` (`-12` tài khoản)**.
   * Tổng tin nhắn với AI giảm mạnh từ **`2.213` → `2.049` (`-164` tin, tương đương `-7,41%` toàn bộ log chat!)**.
   * Tổng sự kiện trình phát video giảm từ **`47.673` → `46.204` (`-1.469` dòng, `-3,08%`)**.
   * Số người viết Sổ hiểu bài giảm từ **`28` → `25` (`-10,7%` — loại được 1 tài khoản `dev` và 2 tài khoản UAT `(không ghi)`)**.

---

## Năm ngã rẽ (Bước 3 — Người 1 thực hiện N1, N2, N3 · Người 2 thực hiện N4, N5)

| # | Ngã rẽ | Phương án chọn | Số (Phương án chọn) | Phương án bỏ | Số (Phương án bỏ) | Vì sao chọn |
|---|---|---|---|---|---|---|
| **N1** | **Lọc tài khoản** | **Lọc bỏ cả 3 nhóm phi lớp học:** `dev` (5), `labcoach-k3` (21) và `(không ghi)` (53), giữ đúng 6 nhóm lớp học viên chính thức. | **2.036** tài khoản · **674** người hoạt động · **2.049** tin chat · **25** người viết Sổ | **(a) Không lọc gì** (giữ nguyên toàn bộ `01_learners.csv`)<br>*(Hoặc chỉ lọc `dev` + `labcoach-k3`, giữ `(không ghi)`)* | **(a) 2.115** tài khoản · **686** người hoạt động · **2.213** tin chat · **28** người viết Sổ<br>*(2.089 TK · 683 active · 2.079 tin)* | Giữ nguyên sẽ làm kỹ sư `HV11B9E8` (`dev`, 81 tin) thành top 1 user toàn app; giữ `(không ghi)` vẫn lọt các tài khoản UAT nội bộ tạo lẻ ngày `13/10`, `17/11` hỏi ai làm slide và tạo sổ rỗng. Lọc cả 3 nhóm (`-7,4%` tin nhiễu) bảo đảm mọi con số phản ánh đúng học viên thật. |
| **N2** | **Ai là người hoạt động, trong khoảng thời gian nào** | **Người học có ≥ 1 sự kiện chủ động ở bất kỳ file hành vi nào (`02 ∪ 04 ∪ 05 ∪ 07 ∪ 08`) trên toàn kỳ `16/09–30/11`**, nhưng **khi tính tỷ lệ của từng tính năng thì khóa mẫu số theo đúng cửa sổ thời gian file đó bắt đầu ghi log** (ví dụ Video tính từ `06/10`, Sổ hiểu bài tính trên người hoạt động từ `17/11`). | **674** người hoạt động toàn kỳ (`33,10%` / 2.036 TK); trong đó khung chung từ `06/10` là **589** người, khung từ `17/11` là **314** người | **(a) Chỉ đếm người có mặt trong `02_app_sessions.csv`**;<br>hoặc **(b) Cắt bỏ cứng mọi dữ liệu trước `06/10`** cho tất cả các bảng | **(a) 601** người hoạt động (bỏ sót **73** người học lớp `3A/3B` có chat ở file `05` từ `16/09–24/09` trước khi file `02` bắt đầu ghi ngày `25/09`!)<br>**(b) 589** người (mất trắng giai đoạn học đầu khoá K4 tháng 9) | Các bảng bắt đầu ghi lệch ngày (`05` từ `16/09`, `02` từ `25/09`, `04` từ `06/10`, `08` từ `17/11`). Nếu chỉ nhìn file `02` sẽ xóa nhầm `73` học viên thật đã hỏi bài từ tháng 9; ngược lại nếu không khóa mẫu số theo mốc thời gian từng tính năng thì tính năng ra mắt muộn sẽ bị chia cho mẫu số bất công. |
| **N3** | **Thế nào là "xem hết" (và một lượt xem là gì)** | **Đơn vị:** Mỗi cặp duy nhất `(ma_hv, video)` có `do_dai_giay` hợp lệ (gộp mọi lần mở của người đó trên video đó; loại 6 video trống độ dài = 31 cặp).<br>**Luật "xem hết":** Hợp (union) các khoảng giây trong `cac_doan_da_xem` **đã khử trùng lặp và cắt trần tại `do_dai_giay`** đạt **`≥ 80%` thời lượng video**. | **2.095 / 4.931 = 42,49%** cặp `người × video` xem hết (tương ứng **208 / 584 = 35,62%** người xem video có ≥ 1 video xem hết; nếu nâng ngưỡng `≥ 90%` là `41,21%`) | **(a) Đếm theo từng dòng `video_opened` (`9.661` lần mở)**;<br>**(b) Dùng sự kiện `video_ended`** để kết luận xem hết;<br>**(c) Cộng thẳng độ dài các đoạn** không khử trùng lặp | **(a) ~21,7%** trên số lần mở (phạt oan người chia 2 lần xem tiếp);<br>**(b) 1.977 / 4.931 = 40,09%** cặp có `video_ended` (nhưng chứa **87 cặp giả** có độ phủ thực `< 80%`!);<br>**(c) 948 / 4.931 cặp (`19,23%`) bị vượt `> 100%`** độ dài video | (1) Dữ liệu chứng minh **kéo thanh tua nhảy tới sát cuối vẫn bắn `video_ended`** (điển hình `HV413E00 × d08-r1-v04`: mở ở `0s` → `video_seeked 0 → 158.4s` → phát `158.4–170.5s` → bắn `video_ended` dù chỉ xem thực **12,1s = 7,1%**!). (2) Cộng thô không gộp khoảng trùng làm gần 1/5 số cặp vượt quá 100%. Gộp khoảng không trùng trên cặp `(ma_hv, video)` ngưỡng `≥ 80%` đo đúng lượng nội dung thực sự đã phát qua mắt người học. |
| **N4** | **Ai dùng Sổ hiểu bài, mẫu số** | `[Phần của Người 2]` | `[Người 2 điền]` | `[Phần của Người 2]` | `[Người 2 điền]` | `[Phần của Người 2]` |
| **N5** | **Thế nào là quay lại** | `[Phần của Người 2]` | `[Người 2 điền]` | `[Phần của Người 2]` | `[Người 2 điền]` | `[Phần của Người 2]` |

---

## Kiểm tay 10 cặp người × video (Bước 4 — Người 1 thực hiện)

Lấy mẫu ngẫu nhiên **10 cặp `(ma_hv, video)`** bằng `random.seed(2026)` trên tập `4.931` cặp hợp lệ, đọc trực tiếp từng dòng sự kiện trong `04_video_events.csv` và đối chiếu với luật N3 (`độ phủ không trùng ≥ 80%`):

- **Kết quả đối chiếu:** **Khớp `10 / 10` (`100%`)** giữa phán đoán đọc log bằng mắt thường và kết quả chạy luật N3.

| # | Cặp `ma_hv × video` (`do_dai_giay`) | Tóm tắt dấu vết thực tế đọc từng dòng trong `04_video_events.csv` | Tự kết luận tay | Luật N3 (`uniq_cov`) | Khớp? |
|---|---|---|---|---|---|
| 1 | `HV2FBEA3 × d12-r1-v03` (`190,1s`) | Mở từ `0s` lúc `15:43:20`, phát liền mạch 2 đoạn `0–150.1` (`pause`) rồi `150.1–190.1` (`ended`), tốc độ `1x`, `0` lần chuyển tab, có `video_ended`. | **Xem hết** | `190,1s` (`100,0%`) → **Xem hết** | ✅ Khớp |
| 2 | `HV761844 × d05-r2-v01` (`288,9s`) | Mở 3 lần (ngày `12/11` và `30/11`), cả 4 dòng `video_segments_flushed` đều có `cac_doan_da_xem` **trống** và `ly_do_ghi = hidden` (`so_lan_chuyen_tab = 1`) — mở ra rồi chuyển tab ngay chưa phát giây nào. | **Chưa xem hết** | `0,0s` (`0,0%`) → **Chưa xem hết** | ✅ Khớp |
| 3 | `HVC9ADBE × d01-r1-v01` (`343,8s`) | Mở 6 lần trong chiều `10/11`, có 2 lần tua (`0 → 24.1 → 101.1`) rồi chuyển tab (`hidden`), toàn bộ `cac_doan_da_xem` đều trống. | **Chưa xem hết** | `0,0s` (`0,0%`) → **Chưa xem hết** | ✅ Khớp |
| 4 | `HVD0A749 × d02-r2-v05` (`223,8s`) | Chỉ có duy nhất 1 dòng `video_opened` ở `0s` lúc `14:31:14`, không phát đoạn nào sau đó. | **Chưa xem hết** | `0,0s` (`0,0%`) → **Chưa xem hết** | ✅ Khớp |
| 5 | `HV2CCF09 × d06-r1-v01` (`321,0s`) | Mở lúc `22:08:38`, xem liên tục 2 đoạn `0–270.3` và `270.3–321` trong ~6 phút thực tế (`spd = 1`, `tab = 0`), kết thúc trọn vẹn. | **Xem hết** | `321,0s` (`100,0%`) → **Xem hết** | ✅ Khớp |
| 6 | `HV54F4B8 × d08-r1-v02` (`182,4s`) | Xem kỹ, dừng `pause` 5 lần để nghiền ngẫm nối khít từng đoạn (`0–10.2`, `10.2–56.1`, `56.1–71.8`, `71.8–128.4`, `128.4–148.1`, `148.1–182.4`), `tab = 0`. | **Xem hết** | `182,4s` (`100,0%`) → **Xem hết** | ✅ Khớp |
| 7 | `HVFF3C3A × d06-r1-v03` (`201,2s`) | Mở lúc `23:41:21`, dừng `pause` 4 chặng nối tiếp phủ kín `0 → 201.2s` trong 7 phút thực tế (`spd = 1`, `tab = 0`). | **Xem hết** | `201,2s` (`100,0%`) → **Xem hết** | ✅ Khớp |
| 8 | `HVEFB0C8 × d26-r1-v10` (`527,4s`) | Chỉ có 1 dòng `video_opened` từ `0s`, thoát ngay không phát giây nào. | **Chưa xem hết** | `0,0s` (`0,0%`) → **Chưa xem hết** | ✅ Khớp |
| 9 | `HVAB72D7 × d03-r2-v05` (`197,9s`) | Lần 1 (`00:19:27`) xem trọn `0–155.9` + `155.9–197.9` (`100%`). Ba tiếng sau (`03:20:27`) mở lại video này và tua tới `180.2 → 191.1` để xem lại đoạn cuối. *(Nếu đếm theo lượt `video_opened` sẽ tưởng lần mở thứ 2 bị bỏ dở 0%, nhưng gộp theo cặp `ma_hv × video` phản ánh đúng người học đã hoàn thành bài và mở lại tra cứu!).* | **Xem hết** | `197,9s` (`100,0%`) → **Xem hết** | ✅ Khớp |
| 10 | `HVF85641 × d26-r1-v01` (`778,4s`) | Mở ngày `14/10` và `23/10` với 10 dòng `video_segments_flushed` liên tiếp `ly_do = hidden` nhưng `cac_doan_da_xem` đều rỗng (`0s`). *(Nếu ai ngây thơ đếm số dòng sự kiện `>= 10 dòng` là "xem nhiều" sẽ kết luận sai hoàn toàn!).* | **Chưa xem hết** | `0,0s` (`0,0%`) → **Chưa xem hết** | ✅ Khớp |

---

## Đối chiếu với AI (Bước 4 — `[Phần của Người 2]`)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên): `[Người 2 điền]`
- Số của chúng tôi: `[Người 2 đối chiếu với N3 ở trên]`
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào: `[Người 2 điền]`

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI: `[Người 2 điền]`
- Số của chúng tôi: `[Người 2 điền]`
- Khác ở đâu, vì sao: `[Người 2 điền]`

---

## Dashboard (Bước 5 — `[Phần của Người 2 chủ trì · Phần C phối hợp ở Chặng 4]`)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** link Sheets hoặc Looker Studio (quyền xem), hoặc file trong `dashboard/`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| `[Người 2 điền]` | | | | |

### B. Theo tính năng
- **Video:** `[Người 2 điền]`
- **Trợ giảng AI:** `[Người 2 điền]`
- **Sổ hiểu bài:** `[Người 2 điền]`

### C. Phân nhóm người dùng (điền ở Chặng 4 — xem bảng số liệu Người 1 đã tính sẵn tại `work/4-segments.md`)

### Ba insight (`[Phần của Người 2]`)

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | `[Người 2 điền]` | | |
| 2 | `[Người 2 điền]` | | |
| 3 | `[Người 2 điền]` | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data? `[Người 2 điền]`
