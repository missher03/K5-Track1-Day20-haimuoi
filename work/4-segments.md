# Chặng 4 · Phân nhóm, pro user, trả lời sếp

## Định nghĩa nhóm (Bước 1 — Người 1 thực hiện)

Tập phân tích gồm **`674` học viên chính thức có hoạt động** (đã lọc bỏ hoàn toàn `79` tài khoản phi lớp học gồm `dev` [5], `labcoach-k3` [21], `(không ghi)` [53] theo Ngã rẽ N1).

Để **tránh bẫy suy luận vòng lặp (circularity)** khi đối chiếu sang kết quả xem hết video, chúng tôi chỉ dùng **2 trục đếm hành vi độc lập** để chia nhóm:
1. **Độ đều đặn (`so_ngay_hoat_dong`):** Số ngày lịch khác nhau người học có phát sinh dấu vết trên `02, 04, 05, 07, 08`.
2. **Mức chủ động tương tác với AI & Sổ hiểu bài:** Số tin nhắn **tự viết** trong `05_tutor_chat.csv` (đã bóc tách riêng toàn bộ tin bấm nút tự điền `bam_nut`: *"giải thích giúp mình đoạn này trong bài giảng..."* và *"Vì sao mình chọn sai câu này?"*) và số ý chính tự viết trong `07_notebook_entries.csv`.

| Nhóm | Định nghĩa (tính được trực tiếp bằng số đếm hành vi) | Số người | % trên người hoạt động (`N = 674`) |
|---|---|---|---|
| **1. Ghé qua** | Chỉ phát sinh hoạt động trong đúng **`1` ngày lịch duy nhất** rồi không quay lại. | **262** | **38,9%** (`262 / 674`) |
| **2. Học đều** | Có từ **`≥ 2` ngày hoạt động**, quay lại theo đợt học để xem bài nhưng ít tương tác sâu với AI/Sổ (chưa đạt ngưỡng nhóm Học chủ động). | **359** | **53,3%** (`359 / 674`) |
| **3. Học chủ động (Pro user)** | Có từ **`≥ 4` ngày hoạt động** **VÀ** chủ động xử lý kiến thức bằng AI/Sổ (**`≥ 5` tin chat tự viết** không tính bấm nút **HOẶC** **`≥ 2` mục tự viết trong Sổ hiểu bài**). | **53** | **7,9%** (`53 / 674`) |

**Đã kiểm nhóm Pro user không lẫn tài khoản test, UAT, nội bộ và không bị nhiễu do bấm nút:**
1. **Kiểm tra `nhom_lop`:** Rà soát toàn bộ `53` mã `ma_hv` trong nhóm Pro user xác nhận `100%` thuộc các lớp học viên chính thức (`AI20K Level 3-4`, `3A`, `3B`), không lọt bất kỳ tài khoản `dev` (như `HV11B9E8` — 81 tin), `labcoach-k3` hay `(không ghi)` nào.
2. **Phát hiện & chặn thành công bẫy "nhắn nhiều nhờ bấm nút":** Tài khoản **`HV0C9965`** (`AI20K Level 3-4`) đứng Top #2 tin nhắn toàn khoá với **`72` tin chat**, nhưng khi chạy bộ lọc tách `bam_nut` thì phát hiện **`72 / 72` tin (`100%`) đều là câu bấm nút bôi đen trên slide (`0` tin tự viết, `0` phản hồi bạn học AI, `0` mục Sổ hiểu bài)**! Nhờ tách `bam_nut` ngay từ công thức chia nhóm, `HV0C9965` được xếp đúng vào nhóm **Học đều** thay vì bị gọi nhầm là Pro user.

---

## So sánh ba tính năng giữa các nhóm (Người 1 thực hiện)

*(Lưu ý: Chỉ số **Video xem hết** hoàn toàn không nằm trong công thức định nghĩa nhóm, nên sự chênh lệch dưới đây là bằng chứng hành vi độc lập kiểm chứng Giả thuyết 2 ở Chặng 2).*

| Nhóm (`N`) | Video bài giảng *(theo luật N3: độ phủ không trùng ≥ 80%)* | Trợ giảng AI *(đã tách tin tự viết vs. tin bấm nút)* | Sổ hiểu bài *(07 & 08)* |
|---|---|---|---|
| **1. Ghé qua** (`262`) | • Trung bình mở **`2,16`** video/người, xem hết **`0,09`** video/người<br>• Tỷ lệ cặp `người × video` xem hết: **`4,2%`**<br>• Có ≥ 1 video xem hết: **`4,2%`** (`11/262`) | • Có gửi ≥ 1 tin tự viết: **`39,7%`** *(chủ yếu lớp K4 tháng 9 thử chat buổi đầu)*<br>• TB **`1,54`** tin tự viết · **`0,05`** tin bấm nút · **`0,23`** lần đáp bạn AI | • Mở tab sổ: **`5,3%`**<br>• Có viết ≥ 1 ý: **`1,1%`** (`3/262`, TB `0,02` ý/người) |
| **2. Học đều** (`359`) | • Trung bình mở **`9,15`** video/người, xem hết **`3,84`** video/người<br>• Tỷ lệ cặp `người × video` xem hết: **`42,0%`**<br>• Có ≥ 1 video xem hết: **`42,3%`** (`152/359`) | • Có gửi ≥ 1 tin tự viết: **`29,2%`**<br>• TB **`1,07`** tin tự viết · **`0,87`** tin bấm nút · **`0,17`** lần đáp bạn AI | • Mở tab sổ: **`21,4%`**<br>• Có viết ≥ 1 ý: **`3,6%`** (`13/359`, TB `0,09` ý/người) |
| **3. Học chủ động / Pro user** (`53`) | • Trung bình mở **`20,98`** video/người, xem hết **`13,06`** video/người<br>• Tỷ lệ cặp `người × video` xem hết: **`62,2%`** *(cao gấp **1,48 lần** nhóm Học đều và **14,8 lần** nhóm Ghé qua)*<br>• Có ≥ 1 video xem hết: **`84,9%`** (`45/53`) | • Có gửi ≥ 1 tin tự viết: **`98,1%`** *(1 người còn lại chuyên dùng Sổ hiểu bài 14 mục)*<br>• TB **`13,87`** tin tự viết · **`3,83`** tin bấm nút · **`2,96`** lần đáp bạn AI | • Mở tab sổ: **`41,5%`**<br>• Có viết ≥ 1 ý: **`17,0%`** (`9/53`, TB `1,19` ý/người — đóng góp `63/101` bản ghi sổ của toàn học viên!) |

---

## Chân dung 4 pro user (Người 1 đọc 2 · Người 2 đọc 2)

*(Gợi ý 2 mã Pro user sáng giá thuộc lớp `AI20K Level 3-4` đã lọc sạch cho **Người 2** đọc tiếp để không trùng: **`HV2CCF09`** [5 ngày, xem hết 21/24 video, 38 tin tự viết, 30 lần tranh luận với bạn học AI] và **`HVE1F2C5`** [12 ngày, xem hết 15/21 video, 31 tin tự viết, 12 lần đáp bạn học AI] — hoặc **`HV4BC9CA`** có dùng cả Chat lẫn Sổ hiểu bài).*

| Mã (`nhom_lop`) | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của toàn bộ tin | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| **`HVFE6ABE`** (`AI20K Level 3-4`) | Học rất đều **15 ngày** liên tục (`09/11–25/11`, gần như cách 1–2 ngày/lần), tập trung vào 2 khung cố định: **08:00–09:00 sáng** trước giờ học và **22:00–23:00 đêm**. Hoàn thành **`53/57` video (`93%`)**, dừng `pause` 128 lần để ghi chép và viết tới **`19` ý chính Sổ hiểu bài** (`29` lượt nhờ chấm, nhiều mục sửa lại 2–3 lần). | Hỏi rải dọc các bài Ngày 1→11, thường dừng ở giữa/cuối video (`115s–345s`) ngay sau khi gặp khái niệm trừu tượng hoặc vừa làm sai câu quiz (`dang_lam_bai = da_lam`), kết hợp đối đáp với Ducky, Cụt, Naveen. | Tổng **`51` tin**:<br>• `coc_loc`: `0`<br>• `ngoai_bai`: `0`<br>• `bam_nut`: `30` *(17 bôi đen slide, 11 hỏi câu sai, 1 nút sổ `T01877`, 1 nghi chép gợi ý `T01425`)*<br>• `dap_ngan`: `1` (`T01437`)<br>• `tu_hoi`: `9`<br>• `hoi_sau`: `6` (`T00831, T00833, T00834, T01431, T01433, T01681`)<br>• `neu_y_rieng`: `5` (`T00902, T00903, T00904, T00972, T01491`) | **Sâu thật sự.** Dù dùng tiện ích bấm nút nhiều (`30` tin), phần tự gõ (`21` tin) có tới **`11/21` tin (`52,4%`) ở bậc Đào sâu (`hoi_sau`) và Kiến tạo (`neu_y_rieng`)**, đồng thời tự viết lại 19 mục Sổ hiểu bài bằng lời riêng. | **100% để hiểu bản chất:** chỉ bấm hỏi *sau khi* đã tự làm xong quiz (`da_lam`), tự đặt phép ẩn dụ (*ví Agent Card như thẻ sinh viên* ở `T01681`), đem trải nghiệm chạy prompt thật vào hỏi (`T00904`) và phản biện cơ chế tính phí token (`T01491`). | **Đạt 1/5 hoàn hảo, 4/5 lộ lỗi ngữ cảnh nghiêm trọng:**<br>1. `T00830`: **Đúng & rõ**.<br>2. `T00833` (& `T00834`): **Từ chối nhầm (False Refusal)** — hỏi nối tiếp ví dụ nhóm cho *chi phí chìm & hiệu ứng neo* Ngày 2 nhưng Snoop lạc ngữ cảnh sang bài giới thiệu lớp nên từ chối 2 lần.<br>3. `T00972`: **Lỗi kịch bản bạn AI** — trả lời Cụt ở Ngày 3 nhưng AI đáp chệch sang lời chào cứng Ngày 4.<br>4. `T01707`: **Kẹt ngữ cảnh quiz cũ** — hỏi cách tính *confusion matrix* nhưng Snoop lặp lại lời giải câu *Precision/Recall* trước đó.<br>5. `T01877`: **Ghép nhầm bài** — hỏi ý *AI, ML và LLM* nhưng Snoop trả lời nhầm sang câu quiz *Sampling mưa 30%*. | Nguyễn Văn Quốc (Người 1) |
| **`HV949369`** (`AI20K Level 3-4`) | Học **8 ngày** theo 2 đợt tập trung (`08/11–12/11` và `22/11–26/11`), chủ yếu cày đêm khuya **`22:00–00:59`** và chiều `15:00`. Xem rất trọn vẹn **`23/25` video (`92%`)**, dừng `pause` 78 lần, chỉ tua 18 lần; không dùng Sổ hiểu bài (`0` mục). | Ở Ngày 1 & đầu Ngày 4: dừng giữa video (`68s–363s`) để tự tóm tắt kiểm chứng và phản biện bạn học AI. Nhưng sang Ngày 3 & Ngày 5: thường gõ yêu cầu tóm tắt ngay đầu video (`12,7s–34,6s`). | Tổng **`36` tin**:<br>• `coc_loc`: `0`<br>• `ngoai_bai`: `0`<br>• `bam_nut`: `2` (`T00664, T00673`)<br>• `dap_ngan`: `2` (`T00679, T00681`)<br>• `tu_hoi`: `22` *(trong đó 9 câu hỏi khái niệm + **13 câu gõ `"Tóm tắt phần này"`**)*<br>• `hoi_sau`: `3` (`T00661, T00671, T00696`)<br>• `neu_y_rieng`: `7` (`T00660, T00662, T00667, T00669, T00676, T00686, T00694`) | **Nửa đầu rất sâu (`10` tin mức 3–4), nửa sau chuyển sang dùng nông kiểu "mì ăn liền".** Minh chứng điển hình vì sao đếm `34` tin tự viết chưa đủ: phải đọc log mới thấy 13 tin sau là lệnh nhờ tóm tắt nhanh. | **Kết hợp cả hiểu sâu lẫn rút ngắn thời gian:** ở Ngày 1 tự diễn giải lại kiến thức và đặt ví dụ số học kiểm tra hiểu bài (`T00660, T00667, T00669`), không hề xin đáp án quiz; về sau dùng Snoop như công cụ đọc lướt tóm tắt phần học (`T01781, T01906`). | **4/5 tốt, 1/5 vướng bắt bẻ trạng thái:**<br>1. `T00660`: **Đúng & sửa sai khéo** chỗ học viên nhầm ML chỉ là gán nhãn.<br>2. `T00667`: **Đúng & rõ**, xác nhận chuẩn phân biệt *ổn định vs. đúng*.<br>3. `T00669`: **Máy móc bắt bẻ trạng thái quiz** — học viên tự đặt ví dụ `temperature = 0 vs 2` nhưng Snoop báo *"không có câu quiz nào về temperature đang mở"*.<br>4. `T00694`: **Rất tốt**, Naveen xoáy tiếp câu hỏi phản biện.<br>5. `T01781`: **Đúng & gọn**, tóm đúng Phần 2 Ngày 5. | Nguyễn Văn Quốc (Người 1) |
| `[Người 2 chọn — gợi ý HV2CCF09]` | `[Người 2 điền]` | `[Người 2 điền]` | `[Người 2 điền]` | `[Người 2 điền]` | `[Người 2 điền]` | `[Người 2 điền]` | `[Người 2]` |
| `[Người 2 chọn — gợi ý HVE1F2C5]` | `[Người 2 điền]` | `[Người 2 điền]` | `[Người 2 điền]` | `[Người 2 điền]` | `[Người 2 điền]` | `[Người 2 điền]` | `[Người 2]` |

---

## So với số đông (Ghi nhận từ phần đọc của Người 1 — Người 2 bổ sung sau khi đọc thêm 2 Pro user)

- **Điều Pro user làm mà số đông không làm:** Thay vì chỉ xem thụ động hoặc bấm nút bôi đen rồi dừng ở câu trả lời đầu tiên của AI, Pro user sử dụng khung chat như **bàn thử nghiệm cách hiểu của chính mình**: họ tự diễn đạt lại khái niệm theo lời riêng để nhờ AI bắt lỗi (như `HV949369` ở `T00660`, `T00662`), hoặc đặt phép so sánh/ví dụ đời thực nối tiếp ngay sau câu trả lời đầu tiên (như `HVFE6ABE` ví *Agent Card như thẻ sinh viên* ở `T01681` và so sánh cước tin nhắn điện thoại với token AI ở `T01491`), đồng thời chủ động dùng nút giải thích câu sai *sau khi* đã tự chọn đáp án (`dang_lam_bai = da_lam`).
- **Có thể "dạy" hành vi này cho số đông qua thiết kế sản phẩm được không?** **Hoàn toàn được:** Hiện tại các nút bấm nhanh trên slide đang dạy số đông thói quen thụ động (*"giải thích giúp mình đoạn này..."* → AI giảng một chiều). Thay vì để Snoop trả lời xuôi hết rồi kết thúc, ở cuối mỗi câu giải thích nút bấm, Snoop có thể thêm 1 câu gợi mở ngắn kiểu *"Nếu ví khái niệm này với 1 tình huống trong công việc của bạn, bạn sẽ ví với gì?"* hoặc nút chuyển 1 chạm sang ô viết nhanh của **Sổ hiểu bài** ngay tại mốc giây đó.

---

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Insight 1 (Người 1 thực hiện — Lỗi "trói nhầm ngữ cảnh" của trợ giảng AI làm gãy đúng những khoảnh khắc học sâu nhất):** Khi các Pro user bước sang mức tư duy bậc cao (`hoi_sau` xin ví dụ tình huống mới hoặc `neu_y_rieng` tự đặt ví dụ giả định), cơ chế truyền ngữ cảnh hiện tại của Snoop đôi khi bị kẹt vào bài giới thiệu hoặc trạng thái câu quiz cũ nên từ chối nhầm hoặc trả lời lạc đề — điển hình ở `HVFE6ABE` mã tin `T00833`, `T00834` (xin *"ví dụ về hai hiệu ứng trên"* cho nhóm nhưng bị từ chối nhầm là ngoài bài), `T01707`, `T01877` (kẹt lời giải câu quiz khác), và ở `HV949369` mã tin `T00669` (tự nêu *"ví dụ ở temperature = 0 thì nắng = 100%"* nhưng bị bắt bẻ không có câu quiz nào đang mở).
2. **Insight 2 (`[Phần của Người 2 bổ sung từ Pro user #3 & #4]`):** `[Người 2 điền tại đây, kèm ít nhất 2 mã tin T... từ ≥ 2 người]`

**Đề xuất cho sản phẩm (Đề xuất từ Người 1 để chốt chung):** Sửa pipeline truyền ngữ cảnh của Trợ giảng Snoop theo hướng **luôn đính kèm 2–3 lượt hội thoại gần nhất của phiên hiện tại + nội dung bài giảng tại đúng `ngay_hoc` / `video` đang mở, đồng thời gỡ bỏ/reset cờ `dang_lam_bai` ngay khi người học chuyển sang gõ câu hỏi tự do mới** để chấm dứt hiện tượng từ chối nhầm (`T00833`) và trả lời lộn câu quiz (`T01707`, `T01877`).

**Sự kiện còn thiếu (Đề xuất từ Người 1 để chốt chung):** Hệ thống đang thiếu hoàn toàn **sự kiện trả lời câu hỏi Checkpoint giữa video** (ví dụ `checkpoint_answered` gồm `ma_hv`, `video`, `checkpoint_id`, `lua_chon`, `dung_hay_sai`, `lan_thu`) — hiện tại không thể đo trực tiếp tỷ lệ người học trả lời đúng ngay trong bài giảng trước và sau khi hỏi Snoop!

---

## Trả lời sếp (Bước 3 — `[Phần của Người 2 chủ trì soạn · Hai người cùng chốt]`)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ): `[Người 2 điền]`

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| `[Người 2 điền]` | | |
| `[Người 2 điền]` | | |
| `[Người 2 điền]` | | |

**Một đề xuất cho đội sản phẩm:** `[Người 2 điền / chốt từ đề xuất trên]`

**Một điều tracking còn thiếu:** `[Người 2 điền / chốt từ sự kiện thiếu trên]`
