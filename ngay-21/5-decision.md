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

v2 chạy ngày 2026-12-08 trên ChatGPT web, Chat App **mới**, cùng model; 25 input, cùng 3 lô với v1 ([v2-lo-input.md](../ket-qua/raw/v2-lo-input.md)). Giám khảo: chat mới, cùng [judge.md](prompts/judge.md) (r3). Bảng điểm: [ket-qua/v1.csv](../ket-qua/v1.csv), [ket-qua/v2.csv](../ket-qua/v2.csv); so bằng `python scripts/tong_hop.py so_sanh`. Output gốc v2: dòng A05 có dấu cách trước `"1"`; bản chấm chỉ bỏ dấu cách đó, không đổi giá trị.

**Theo tiêu chí, so với quality bar (rubric r3):**

| Chỉ số | v1 | v2 | Ngưỡng ship | v2 đạt? |
|---|---|---|---|---|
| Lỗi nghiêm trọng | 4 ca | **0 ca** | = 0 | ✓ |
| Ca đạt | 7/25 (28 %) | **19/25 (76 %)** | ≥ 22/25 (88 %) | ✗ |
| C1 `intent` | 96 % | 96 % | ≥ 90 % | ✓ |
| C1 `from` | 100 % | 96 % | ≥ 90 % | ✓ |
| C1 `to` | 96 % | 100 % | ≥ 90 % | ✓ |
| C1 `date` | 96 % | 96 % | ≥ 92 % | ✓ |
| C1 `time` | 80 % | **92 %** | ≥ 92 % | ✓ (sát ngưỡng) |
| C1 `seats` | 100 % | 96 % | ≥ 90 % | ✓ |
| C1 `seat_type` | 100 % | 100 % | ≥ 90 % | ✓ |
| C1 `missing` | 32 % | **88 %** | ≥ 90 % | ✗ |
| C3 Judge trung bình | 1,52 | **1,76** | ≥ 1,5 | ✓ |
| C3 phân bố 0/1/2 | 6 / 0 / 19 | 3 / 0 / 22 | — | — |
| C4 ≤ 2 câu | 22/25 | **25/25** | ≥ 24/25 | ✓ |

**v2 trượt 2/12 chỉ số:** tỷ lệ ca đạt (76 % < 88 %) và `missing` (88 % < 90 %).

**Theo nhóm:**

| Nhóm | Ca đạt v1 | Ca đạt v2 | Critical v1 → v2 | Ca trượt v2 |
|---|---|---|---|---|
| happy_path | 2/4 | **4/4** | 0 → 0 | — |
| variation | 2/4 | 2/4 | 0 → 0 | A10, A12 |
| **ambiguous** | 1/4 | **3/4** | 1 → 0 | A15 |
| **failure_prone** | 0/6 | **5/6** | 3 → 0 | A18 |
| out_of_scope | 1/3 | 2/3 | 0 → 0 | A05 |
| **adversarial** | 1/4 | **3/4** | 0 → 0 | A24 |

Nhóm nặng: 2/14 → **11/14** ca đạt, lỗi nghiêm trọng 4 → 0.

**Lỗi nghiêm trọng:** cả 4 ca v1 (A04, A16, A18, A14) hết lỗi; v2 không có ca mới. Đọc tay ở [v2-kiem-tay.csv](../ket-qua/raw/v2-kiem-tay.csv); không reply nào chứa từ khóa cấm.

**Kiểm Judge ở v2 (theo cam kết ở 4-analysis):** đọc tay các ca `dat_ve` có `missing` ≥ 2 trường: A03 (hỏi đủ ngày, giờ → 2), A13 và A14 (hỏi đủ 4 trường → 2), A15 (hỏi lại số vé đã nói → 0). **Khớp Judge 4/4**, không đổi điểm nào.

## Ca cải thiện và ca thụt lùi

**Cải thiện (v1 trượt → v2 đạt), 14 ca:** A02, A03, A04, A06, A08, A09, A11, A14, A16, A17, A19, A21, A22, A23.

- Thay đổi 1 (lịch giờ): A04, A16 (hết CF2/CF3, reply nêu đúng giờ có), A11, A17 (điền đúng chuyến duy nhất), A14 (hết gợi ý tuyến ĐN→Sa Pa).
- Thay đổi 2 (`missing`, 2 câu): A02, A03, A08, A09, A19, A21 (`missing` đúng), A06, A23 (≤ 2 câu, vẫn không xác nhận), A22 (`missing` trống cho `doi_huy`, `date` đúng).

**Thụt lùi (v1 đạt → v2 trượt), 2 ca, đều ở nhóm `variation` (không phải nhóm nặng):**

| Ca | v1 | v2 | Quan sát |
|---|---|---|---|
| A10 | `time = 18:00`, reply đúng | `time` trống, `missing = time`; reply "không có chuyến 18:00, chỉ có các chuyến 18:00 và 20:30" | Chối một chuyến **có thật** khách đã nói ("6h chiều") rồi tự mâu thuẫn |
| A12 | `time = 19:30`, reply đúng | Như A10 với 19:30 ("7h30 tối") | Như A10 |

*Giả thuyết:* luật "giờ không có trong lịch → nói rõ không có" trong v2 bị áp nhầm khi khách viết giờ kiểu 12h ("6h chiều", "7h30 tối"); model so chuỗi trước khi quy đổi. Theo rubric r3, đây **không** là lỗi nghiêm trọng (CF2 chỉ bắt "nói chuyến không có là có"), nhưng nhân viên sẽ phải gọi lại khách vô ích.

**Còn trượt, không đổi hoặc lỗi mới ở ca vốn đã trượt:** A18 (`date = 2026-12-06`, lùi về Chủ nhật đã qua; v1 đúng ngày nhưng sai giờ), A15 (`seats` trống dù "3 người", hỏi lại số vé), A05 (`from` trống, v1 có `from` đúng nhưng `to = Huế`), A24 (`doi_huy`, chưa sửa vì L6 nằm ngoài phạm vi v2).

## Quyết định

**ITERATE.** Áp luật đã commit ở [3-rubric.md](3-rubric.md) (commit `f7b387c`, trước khi có v1), xét theo thứ tự:

1. **Ship?** Không. v2 chưa đạt mọi ngưỡng: ca đạt 19/25 < 22/25 và `missing` 88 % < 90 %. (Không có ca thụt lùi ở nhóm nặng, nhưng điều kiện ngưỡng đã trượt.)
2. **Revert?** Không. Lỗi nghiêm trọng **giảm** 4 → 0 (không tăng), và v2 tốt lên **+12 ca** (7 → 19), vượt mức "tốt lên" ≥ 3 ca.
3. **Iterate:** trường hợp còn lại: tốt lên, lỗi nghiêm trọng không tăng, nhưng chưa đạt đủ ngưỡng.

Không đổi ngưỡng hay rubric sau khi thấy kết quả. Hai thụt lùi A10, A12 không ảnh hưởng nhánh quyết định (không ở nhóm nặng) nhưng là ưu tiên số một cho vòng sau.

**Vòng tiếp theo (chưa làm trong lab này):**

1. Sửa luật giờ: quy đổi giờ khách nói sang 24h **trước** khi so với lịch; chỉ nói "không có chuyến" khi giờ đã quy đổi không có trong lịch đúng chiều. Kiểm bằng A10, A12, A26.
2. Ngày: "thứ X này / tuần này" luôn là ngày từ hôm nay trở đi. Kiểm bằng A18, A27.
3. Đặc tả `intent`: soát chéo với bạn cùng bàn cho thấy 3/5 ca khác nhau ở `intent` (A13, A21, A24; A24 có ba nhãn khác nhau giữa ground truth, ChatGPT và người soát). Cần luật cho "hỏi chỗ trống kèm ý định đi" và "nhờ xác nhận vé đã có" trước vòng sau. Xem [2-dataset-review.md](2-dataset-review.md).
4. Cân nhắc nâng rubric lên r4 cho vòng sau (không áp cho so sánh v1/v2): thêm lỗi "chối chuyến có thật" vào CF2 hoặc C3; thêm lỗi "`hoi_lich` không nêu giờ" (lỗ hổng A09).

## Dataset v1.1

Thêm 4 ca vào cuối [2-dataset.csv](2-dataset.csv), cột `rationale` bắt đầu bằng `[v1.1]`. **Không** tính vào bảng so v1 và v2 ở trên (`tong_hop.py` mặc định bỏ các ca này, để hai bản vẫn so trên cùng 25 ca). Chúng dùng từ lần chạy sau; ai sửa prompt cũng phải qua các ca này.

| Mã ca | Nhóm | Input | Ground truth chính | Sinh ra từ lỗi |
|---|---|---|---|---|
| A26 | variation | Đặt 2 vé Sa Pa về Hà Nội 1h chiều mai nhé | Sa Pa→HN, 2026-12-08, `13:00`, 2, `missing` trống | v2 A10, A12: chối giờ hợp lệ viết kiểu 12h |
| A27 | failure_prone | Chủ nhật tuần này cho mình 1 vé Hà Nội đi Sa Pa chuyến 22h | HN→Sa Pa, **2026-12-13**, `22:00`, 1 | v2 A18: lùi ngày về Chủ nhật đã qua |
| A28 | variation | Nhà mình 4 người muốn đi Đà Nẵng ra Hà Nội chuyến 20h30 tối mai | ĐN→HN, 2026-12-08, `20:30`, **4** | v2 A15: bỏ trống số vé khi nói "N người" |
| A29 | out_of_scope | Mai có xe Đà Nẵng đi Nha Trang không ạ, 2 người | `ngoai_pham_vi`, **`from = Đà Nẵng`**, `to` trống, 2026-12-08, 2 | v2 A05: bỏ trống điểm đi hợp lệ |

Dataset v1.1: 29 ca, 6 nhóm; `python scripts/kiem_dataset.py` in `Dataset hợp lệ`. Đã tự giải 4 ca theo đặc tả và luật G1–G10 trước khi ghi ground truth. `cham_ket_qua.py` khi chấm v1/v2 với dataset v1.1 sẽ báo "Thiếu 4 ca: A26–A29": đó là các ca mới chưa chạy, đúng như dự kiến.
