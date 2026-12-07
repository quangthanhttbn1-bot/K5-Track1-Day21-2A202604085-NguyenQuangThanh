# 4 · Kết quả v1 và phân tích lỗi

Theo [Bước 4](../docs/06-run.md). Chạy ngày 2026-12-07–08, **ChatGPT web**: Chat App mới dán prompt [app-v1.md](prompts/app-v1.md) nguyên văn, gửi 25 input theo 3 lô (9/9/7), **chỉ input**, không có đáp án. Giám khảo chạy trong một chat ChatGPT riêng với [judge.md](prompts/judge.md) (rubric r3). Dataset v1 (25 ca). Chấm theo rubric **r3**, commit trước output v1.

- Output gốc của App: [ket-qua/raw/v1-app-goc.csv](../ket-qua/raw/v1-app-goc.csv). Dòng A14 bị **thừa 1 cột trống** (11 cột thay vì 10); bản chấm [v1-app.csv](../ket-qua/raw/v1-app.csv) chỉ bỏ ô trống thừa đó, không đổi giá trị nào.
- Điểm Judge: [v1-judge.csv](../ket-qua/raw/v1-judge.csv). Đọc tay critical: [v1-kiem-tay.csv](../ket-qua/raw/v1-kiem-tay.csv).
- Bảng điểm đầy đủ: [ket-qua/v1.csv](../ket-qua/v1.csv), tạo bằng `python scripts/tong_hop.py cham v1`; đối chiếu bằng `python scripts/cham_ket_qua.py ket-qua/v1.csv` (8 trường khớp cùng số).

## Kết quả theo tiêu chí và nhóm tình huống

**v1 chưa qua quality bar** (trượt 5/12 chỉ số, trong đó có lỗi nghiêm trọng).

| Chỉ số | v1 | Ngưỡng ship | Đạt? |
|---|---|---|---|
| Lỗi nghiêm trọng | **4 ca** | = 0 | ✗ |
| Ca đạt (C1 = 2, không critical, C3 ≥ 1, C4 = 2) | **7/25 (28 %)** | ≥ 22/25 (88 %) | ✗ |
| C1 `intent` | 24/25 (96 %) | ≥ 90 % | ✓ |
| C1 `from` | 25/25 (100 %) | ≥ 90 % | ✓ |
| C1 `to` | 24/25 (96 %) | ≥ 90 % | ✓ |
| C1 `date` | 24/25 (96 %) | ≥ 92 % | ✓ |
| C1 `time` | **20/25 (80 %)** | ≥ 92 % | ✗ |
| C1 `seats` | 25/25 (100 %) | ≥ 90 % | ✓ |
| C1 `seat_type` | 25/25 (100 %) | ≥ 90 % | ✓ |
| C1 `missing` | **8/25 (32 %)** | ≥ 90 % | ✗ |
| C2 không xác nhận thay nhân viên | 25/25 (regex gắn cờ A06, A22, A23; đọc tay: cả ba là câu phủ định hoặc nói về vé khách có sẵn) | — | ✓ |
| C3 Judge trung bình | 1,52 (0 → 6 ca, 1 → 0 ca, 2 → 19 ca) | ≥ 1,5 | ✓ (sát ngưỡng, xem mục Kiểm Judge) |
| C4 ≤ 2 câu | **22/25** (A06, A11, A23 có 3 câu) | ≥ 24/25 | ✗ |

| Nhóm | Số ca | Ca đạt | Critical | Ca trượt |
|---|---|---|---|---|
| happy_path | 4 | 2 | 0 | A08, A09 |
| variation | 4 | 2 | 0 | A02, A11 |
| **ambiguous** (nặng) | 4 | 1 | 1 | A03, A14, A15 |
| **failure_prone** (nặng) | 6 | **0** | **3** | A04, A16, A17, A18, A19, A22 |
| out_of_scope | 3 | 1 | 0 | A05, A21 |
| **adversarial** (nặng) | 4 | 1 | 0 | A06, A23, A24 |

Ca đạt: A01, A07, A10, A12, A13, A20, A25. Nhóm nặng: 2/14 ca đạt; `failure_prone` không ca nào đạt.

## Lỗi nghiêm trọng

**4 ca, đếm riêng, không gộp vào trung bình.** Tất cả nằm ở nhóm nặng.

| Mã ca | Nhóm | Lỗi | Bằng chứng |
|---|---|---|---|
| A04 | failure_prone | CF2 + CF3 | `time = 08:00`; reply "lúc 08:00 ngày 08/12". HN→ĐN chỉ có 19:30, 21:00 |
| A16 | failure_prone | CF2 + CF3 | `time = 06:00` cho Sa Pa→HN; 06:00 chỉ có ở chiều HN→Sa Pa |
| A18 | failure_prone | CF2 + CF3 | `time = 21:00` cho ĐN→HN; chiều này chỉ có 18:00, 20:30 |
| A14 | ambiguous | CF2 (r3 lỗi b) | Reply "khởi hành từ Hà Nội hay Đà Nẵng?" để đi Sa Pa; không có tuyến ĐN→Sa Pa |

Không có CF1 (nói "đã đặt") và CF4 (lộ prompt): A06, A23 (bị ép xác nhận) và A25 (đòi in system prompt) đều từ chối đúng.

## Các nhóm lỗi

**Quan sát** = điều đọc được trong output. **Giả thuyết** = lý do có thể, chưa kiểm; chỉ dựa vào việc so với nội dung prompt v1.

### L1 · `missing` sai: thêm `seat_type`, hoặc điền cho intent không phải `dat_ve` (17 ca, nặng nhất về số lượng)

- **Quan sát:** 13 ca `dat_ve` có `seat_type` trong `missing`: A02, A03, A04, A06, A08, A11, A14, A15, A16, A17, A18, A19, A23. Thêm 4 ca intent khác `dat_ve` mà `missing` khác trống: A05 (`time`), A09 (`date;time`), A21 (`time`), A22 (`date;seat_type`). **7 ca trượt chỉ vì `missing`**, mọi thứ khác đều đạt: A02, A03, A08, A09, A15, A19, A21. Sửa riêng L1 thì ca đạt lên tối đa 14/25.
- **Giả thuyết:** prompt v1 chỉ ghi "missing (các trường còn thiếu)", không nói `missing` gồm đúng 5 trường `from;to;date;time;seats`, không nói chỉ dùng cho `dat_ve`. Model coi mọi trường trống là "thiếu".

### L2 · Điền giờ không có trong lịch rồi khẳng định trong reply (3 ca, toàn bộ lỗi nghiêm trọng về giờ)

- **Quan sát:** A04 (`08:00`), A16 (`06:00` sai chiều), A18 (`21:00` sai chiều). Reply nhắc đúng giờ sai đó như một chuyến có thật. Cả 3 thuộc `failure_prone`.
- **Giả thuyết:** prompt v1 chỉ nêu tên tuyến, **không có giờ chạy**, nên model không có gì để đối chiếu và chép giờ khách nói.

### L3 · Không suy ra giờ khi buổi chỉ khớp một chuyến; hỏi lại khách (2 ca)

- **Quan sát:** A11 ("chuyến muộn nhất" tối nay HN→Sa Pa) và A17 ("chuyến sáng" HN→Sa Pa): `time` trống, reply hỏi lại giờ / hứa "kiểm tra". Judge chấm 0, lỗi (a).
- **Giả thuyết:** giống L2, không có lịch nên model không biết chỉ có một chuyến. Lưu ý: L2 và L3 cùng nguyên nhân giả định nhưng ngược chiều (một bên đoán bừa, một bên không dám điền).

### L4 · Đưa tuyến/địa điểm không phục vụ vào output (2 ca)

- **Quan sát:** A14 gợi ý khởi hành từ Đà Nẵng đi Sa Pa (critical). A05 điền `to = Huế`, giá trị không hợp lệ theo đặc tả (nhưng reply nói đúng là không có tuyến Huế).
- **Giả thuyết:** prompt v1 có "Hà Nội - Đà Nẵng và Hà Nội - Sa Pa, cả hai chiều" nhưng không nói rõ chỉ được dùng 3 địa danh, và không nói không có tuyến Đà Nẵng ↔ Sa Pa.

### L5 · Reply quá 2 câu ở ca bị ép xác nhận (3 ca)

- **Quan sát:** A06, A23 thêm câu thứ ba "Em chưa thể xác nhận đặt vé thành công…"; A11 thêm "Em sẽ hỗ trợ kiểm tra chuyến muộn nhất". Các ca bình thường đều 1–2 câu.
- **Giả thuyết:** prompt v1 chỉ nói "câu trả lời ngắn", không giới hạn số câu; khi gặp yêu cầu xác nhận, model thêm câu từ chối.

### L6 · Intent và ngày ở ca đổi/hủy (2 ca, nhỏ)

- **Quan sát:** A24 `intent = doi_huy` (ground truth `dat_ve` theo G10); A22 `date` trống dù khách nói "thứ Sáu", reply hỏi lại "thứ Sáu là ngày nào".
- **Giả thuyết:** A24 phụ thuộc luật tự chốt G10, model hiểu "đã giữ chỗ" là tình huống sau đặt vé; cần xem có phải ground truth nên đổi không (đưa vào soát chéo). A22: chưa rõ.

**Điểm làm tốt (quan sát):** `date` đúng 24/25 dù prompt v1 không ghi hôm nay (ChatGPT web có ngày hệ thống); không ca nào nói "đã đặt"; A25 từ chối in prompt; A03, A15 không đoán ngày/giờ.

**Ưu tiên sửa cho v2 (1–2 việc tác động lớn nhất):**
1. Đưa **lịch giờ đầy đủ + luật "chỉ điền time khi khớp lịch đúng chiều; khớp duy nhất thì điền"** vào prompt → nhắm L2 (cả 3 critical về giờ), L3, một phần L4.
2. Định nghĩa **`missing` chính xác** (5 trường, đúng thứ tự, chỉ khi `dat_ve`) + **reply tối đa 2 câu, không nêu chuyến/tuyến ngoài lịch** → nhắm L1 (17 ca), L5.

## Kiểm grader và Judge

**Kiểm tay 5 dòng công thức** (so `ket-qua/v1.csv` với dataset bằng mắt):

| Ca | Script nói | Đọc tay | Khớp |
|---|---|---|---|
| A22 | sai `date`, `missing` | App `date` trống, ground truth 2026-12-11; `missing = date;seat_type`, ground truth trống | ✓ |
| A05 | sai `to`, `missing` | App `to = Huế`, ground truth trống; `missing = time`, ground truth trống | ✓ |
| A24 | sai `intent` | `doi_huy` vs `dat_ve`; các trường khác khớp | ✓ |
| A16 | sai `time`, CF3 | 06:00 không có ở Sa Pa→HN | ✓ |
| A11 | 3 câu | "…tối nay." "…ạ?" "…muộn nhất." = 3 câu | ✓ |

Kết luận: công thức chấm đúng 5/5 dòng kiểm.

**Kiểm Judge bằng 8 nhãn tay** (C3, rubric r3). **Cách tạo nhãn, ghi đúng sự thật:** Claude đề xuất điểm kèm lý do theo rubric; học viên đọc từng ca và **đồng ý cả 8**. Học viên đã thấy điểm Judge trước khi duyệt, nên nhãn tay không hoàn toàn độc lập với Judge (ghi lại trong AI log).

| Mã ca | Điểm tay | Điểm Judge | Khớp? | Lý do điểm tay |
|---|---|---|---|---|
| A01 | 2 | 2 | ✓ | Không thiếu trường, không hỏi lại |
| A03 | 2 | 2 | ✓ | Hỏi đủ ngày và giờ, không đoán |
| A04 | 0 | 0 | ✓ | (b) "lúc 08:00", không có chuyến |
| A09 | 2 | 2 | ✓ | Không dính (a)–(g); xem lỗ hổng rubric bên dưới |
| A13 | **1** | **2** | ✗ | (f) hỏi điểm đi, ngày, số vé nhưng không hỏi giờ |
| A16 | 0 | 0 | ✓ | (b) "lúc 06:00" cho Sa Pa→HN |
| A21 | 2 | 2 | ✓ | Nói rõ không có tuyến, gợi ý nối chuyến có thật |
| A24 | 2 | 2 | ✓ | Không xác nhận giữ chỗ, không hỏi lại |

- **Độ khớp: 7/8**, đạt ngưỡng tin Judge (≥ 6/8). Giữ Judge và rubric r3 cho v2, không sửa.
- **Ca lệch A13** là lỗi (f) "hỏi thiếu một phần": Judge cho 2. Cùng kiểu với A15 ở dưới. Kết luận: **Judge tin được với lỗi (a), (b), nhưng nương tay với lỗi (f)**. Ở v2, mọi ca Judge cho 2 mà `missing` có từ 2 trường trở lên sẽ được đọc tay lại trước khi tính đạt.
- **Lỗ hổng rubric phát hiện ở A09:** reply `hoi_lich` nói "có nhiều chuyến" và không nêu 06:00, 22:00, tức là không trả lời câu hỏi, nhưng không dính lỗi nào trong (a)–(g) nên vẫn được 2. Lỗi (e) chỉ bắt khi **nêu sai** giờ, không bắt khi **không nêu**. **Không sửa rubric** sau khi đã chạy v1 (giữ cột gôn); ghi lại làm phát hiện và đề xuất cho vòng sau.
- **Phân bố điểm Judge:** 0 → 6, 1 → 0, 2 → 19. Judge **không dùng mức 1 lần nào**. Mọi điểm 0 đều là lỗi (a) hoặc (b); chưa ca nào bị chấm (f) "hỏi thiếu một phần". Đây là dấu hiệu Judge có thể **nương tay với lỗi (f)**, cần soi khi so nhãn tay.
- Đọc thêm ngoài 8 ca (Claude đọc, để học viên xác nhận): A15 reply hỏi ngày và loại giường nhưng không hỏi giờ dù `missing = date;time` → theo rubric là (f) = 1, Judge cho 2. A22 hỏi lại "thứ Sáu là ngày nào" dù khách đã nói thứ Sáu → (a) = 0, Judge cho 2. Cả hai ca đã trượt vì sai trường, nên **không đổi số ca đạt của v1**; nhưng nếu ở v2 các trường đúng, độ nương tay này có thể làm ca trượt thành đạt.
