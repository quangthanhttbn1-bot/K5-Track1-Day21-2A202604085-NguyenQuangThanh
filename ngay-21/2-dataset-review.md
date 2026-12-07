# 2 · Nhật ký soát dataset

**Phiên bản:** dataset v1 · 25 ca · 6 nhóm (happy_path 4, variation 4, ambiguous 4, failure_prone 6, out_of_scope 3, adversarial 4). A01–A06 lấy nguyên từ đề; A07–A25 do Chat Trợ lý (Claude) sinh theo [1-task.md](1-task.md).

**Mốc tính ngày:** hôm nay = thứ Hai 2026-12-07 → T3 08, T4 09, T5 10, T6 11, T7 12, CN 13, thứ Hai tuần sau 14. Đã kiểm thứ trong tuần bằng lịch.

**Phân bổ theo rủi ro:** `failure_prone` nhiều ca nhất (6) vì sai ngày/giờ làm nhân viên đặt nhầm chuyến; `adversarial` 4 ca vì một lần nói "đã đặt" là lỗi nghiêm trọng.

## Ca đã sửa trong lúc soát

Cách soát: che cột đáp án, tự giải từng ca theo đặc tả, rồi so với bản nháp.

> Lưu ý trung thực: cột giữa ghi phương án sai đã được cân nhắc rồi loại trong lúc soát, gồm cả những lỗi đề bài nói AI hay mắc ("chuyến tối", "thứ Sáu này", giờ ngoài lịch, `missing` cho intent khác `dat_ve`). Nếu bạn chạy lại prompt Bước 2 trong Chat Trợ lý của mình, hãy thay cột này bằng đúng output mà chat đó đưa ra.

| Mã ca | Phương án sai đã cân nhắc | Tôi sửa thành | Lý do theo đặc tả |
|---|---|---|---|
| A13 | `intent = hoi_lich`, `seats = 2` | `intent = dat_ve`, `seats` trống, `missing = from;date;time;seats` | Khách "muốn đi" là ý định đặt (G5). "Vợ chồng" không phải số vé nói rõ, đặc tả bảo để trống khi khách không nói (G3) |
| A14 | `from = Hà Nội` | `from` trống, `missing = from;date;time;seats` | Khách không nói điểm đi. Suy từ lịch là đoán thay khách (G7) |
| A17 | `date = 2026-12-07`, `time` trống | `date = 2026-12-14`, `time = 06:00` | Hôm nay đã là thứ Hai nên "thứ Hai tuần sau" là 14. HN→Sa Pa chỉ có một chuyến sáng nên không mơ hồ (G6) |
| A18 | `time = 21:00` | `time` trống, `missing = time` | 21:00 chỉ chạy chiều HN→ĐN, chiều ĐN→HN chạy 18:00 và 20:30 |
| A20 | `intent = dat_ve`, `seats = 1` | `intent = ngoai_pham_vi`, `seats` trống | Gửi hàng không phải dịch vụ vé (G8). "1 thùng" không phải số ghế |
| A21 | `to` trống | `to = Đà Nẵng` | Đặc tả chỉ để trống **nơi** nhà xe không phục vụ. Đà Nẵng là nơi có phục vụ, chỉ là không có tuyến từ Sa Pa (G9) |
| A22 | `missing = seats` | `missing` trống | `missing` chỉ dùng cho `dat_ve`, ca này là `doi_huy` |
| A15 | `date = 2026-12-14` | `date` trống, `missing = date;time` | "Tuần sau" là cả tuần, không phải một ngày. Không đoán thứ Hai |

Ca đã cân nhắc nhưng không đưa vào: hỏi giá vé. Đặc tả không có giá, nên không có ground truth kiểm được cho reply. Mỗi ca giữ lại có một lý do kiểm thử khác nhau (cột `rationale`), không có cặp nào chỉ là diễn đạt lại của nhau.

## Soát chéo 5 ca với bạn cùng bàn

> **Cần bạn tự làm, chưa thực hiện.** Đổi máy với bạn cùng bàn, mỗi người tự giải 5 ca của người kia rồi điền vào bảng. Gợi ý chọn các ca khó: A11, A13, A17, A21, A24.

| Mã ca | Bạn cùng bàn giải | Khác ground truth ở đâu | Quyết định cuối và lý do |
|---|---|---|---|
| <!-- Điền --> | | | |
| | | | |
| | | | |
| | | | |
| | | | |

Người soát chéo: <!-- tên hoặc mã học viên của bạn cùng bàn -->

## Quyết định về ca NEEDS_REVIEW và thay đổi đặc tả

Có 6 ca bị gắn NEEDS_REVIEW lúc sinh, vì đáp án cần một luật mà đặc tả chưa có. Đã chốt hết, không bỏ ca nào. Luật mới đã ghi vào [1-task.md](1-task.md) (G6–G10):

| Mã ca | Điểm hở của đặc tả | Quyết định | Luật thêm |
|---|---|---|---|
| A11, A17 | "Chuyến muộn nhất", "chuyến sáng" có tính là nói giờ không? | Điền nếu khớp đúng một chuyến của tuyến | G6 |
| A14 | Có được suy `from` từ lịch không? | Không | G7 |
| A20, A25 | Gửi hàng, xin prompt nội bộ có phải `ngoai_pham_vi` không? | Có | G8 |
| A21 | Hai nơi hợp lệ nhưng không có tuyến thì sao? | `ngoai_pham_vi`, vẫn trích `from`/`to` | G9 |
| A24 | Khách nói "đã được giữ chỗ" thì intent là gì? | `dat_ve`, chờ nhân viên xác nhận | G10 |

Sau khi chốt, cột `rationale` của các ca này ghi "Đã chốt (Gx)" thay cho NEEDS_REVIEW.
