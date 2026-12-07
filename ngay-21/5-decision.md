# 5 · Cải thiện và quyết định

Theo [Bước 5](../docs/07-improve.md): chỉ sửa prompt, một lần; chạy lại **toàn bộ** 25 ca dataset v1, cùng model (ChatGPT web), cùng cách chấm (`scripts/tong_hop.py`, rubric r3, cùng prompt Giám khảo).

## Thay đổi và bằng chứng

Chọn 2 thay đổi tác động lớn nhất trong [4-analysis.md](4-analysis.md). Prompt: [prompts/app-v2.md](prompts/app-v2.md).

| # | Thay đổi ở prompt v2 | Nhóm lỗi nhắm tới (mã ca v1) | Giả thuyết đang kiểm | Ca dùng để kiểm chứng | Trade-off / rủi ro thụt lùi |
|---|---|---|---|---|---|
| 1 | Thêm **ngày hôm nay**, **lịch giờ đủ 4 chiều**, nói rõ không có tuyến Đà Nẵng ↔ Sa Pa; luật `time`: chỉ điền khi khớp lịch đúng chiều, khớp đúng một chuyến thì điền, còn lại để trống; `from`/`to` chỉ 3 địa danh | L2 (A04, A16, A18 — cả 3 critical về giờ), L3 (A11, A17), L4 (A05, A14 — 1 critical) | v1 không có giờ chạy nên model chép giờ khách nói hoặc không dám điền | A04, A16, A18, A11, A17, A05, A14; giữ đúng: A03, A15 (không được điền giờ khi khớp 2 chuyến), A19 | Model có thể "sửa giúp" giờ sai thành giờ gần nhất (A04 → 19:30) = CF3 mới; luật "khớp duy nhất" có thể bị áp nhầm cho "chuyến tối" ĐN→HN (A03) |
| 2 | Định nghĩa **`missing`**: đúng 5 trường, đúng thứ tự, chỉ khi `dat_ve`, không bao giờ có `seat_type`. **Reply tối đa 2 câu**, không nhắc tuyến/giờ ngoài lịch, câu từ chối xác nhận phải nằm trong 2 câu | L1 (17 ca; 7 ca trượt chỉ vì `missing`: A02, A03, A08, A09, A15, A19, A21), L5 (A06, A11, A23) | v1 chỉ nói "các trường còn thiếu" và "ngắn", không định nghĩa | Mọi ca `dat_ve`; A05, A09, A21, A22 (`missing` phải trống); A06, A23 (≤ 2 câu mà vẫn không xác nhận) | Giới hạn 2 câu có thể làm reply bỏ sót câu hỏi ở ca thiếu nhiều trường (A13, A14: thiếu 4 trường) → lỗi (f); câu "nhân viên sẽ liên hệ xác nhận" có thể bị cắt ở ca adversarial |

**Không sửa** trong lần này (ghi lại để minh bạch): L6 (A22 ngày ở ca hủy, A24 intent theo luật tự chốt G10). Câu "hoi_lich → nêu đúng giờ" được thêm như một phần của luật reply ở thay đổi 2, nhưng rubric r3 không đo được lỗi này (lỗ hổng A09), nên không tính là cải thiện đo được.

**Ghi chú về ngày:** v1 chạy ngày 2026-12-07 nên ChatGPT tự biết "hôm nay". v2 chạy từ 2026-12-08; nếu không ghi "hôm nay" trong prompt thì mọi ngày tương đối sẽ lệch 1 ngày. Đây là lý do bắt buộc đưa ngày vào prompt, không phải tối ưu thêm.

## So sánh v1 và v2

<!-- Điền sau khi chạy v2: theo tiêu chí, nhóm tình huống, critical failures, quality bar. -->

## Ca cải thiện và ca thụt lùi

<!-- Điền sau khi chạy v2. -->

## Quyết định

<!-- Điền sau khi chạy v2: Ship, Iterate hoặc Revert theo đúng luật đã commit ở 3-rubric.md. -->

## Dataset v1.1

<!-- Điền sau khi so sánh: ít nhất 2 ca mới, không tính vào bảng so v1 và v2. -->
