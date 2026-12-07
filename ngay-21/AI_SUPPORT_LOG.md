# Nhật ký hỗ trợ AI

Ghi rõ việc AI làm, bạn làm và bạn đã kiểm lại thế nào. Xem [hướng dẫn nộp bài](../docs/08-submission.md).

**Công cụ đã dùng**

| Vai | Công cụ | Ghi chú |
|---|---|---|
| Chat Trợ lý | **Claude Code** (Claude Opus 5.5), chạy trong repo | Viết các file bài làm, script chấm, phân tích; commit vào nhánh `Hoanthien/1` |
| Chat App v1, v2 | **ChatGPT web**, mỗi phiên bản một chat mới, cùng model | Chỉ nhận prompt app và input, không thấy ground truth |
| Giám khảo | **ChatGPT web**, mỗi lần chấm một chat mới | Prompt [judge.md](prompts/judge.md), rubric r3 |

**Ranh giới chung:** Claude Code soạn phần lớn nội dung chữ và script. Học viên chọn bài A, chạy mọi lượt trên ChatGPT (vibe check, App v1, App v2, Giám khảo), dán output nguyên văn, duyệt nhãn tay, và quyết định khi nào commit. Ground truth và luật quyết định đã được commit trước khi có output v1 (xem `git log`).

| Việc | AI làm gì? | Bạn làm gì? | Đã kiểm lại và sửa thế nào? |
|---|---|---|---|
| Chọn bài, định nghĩa task ([1-task.md](1-task.md)) | Claude đọc đặc tả bài A, viết nhiệm vụ, bảng input/output, ràng buộc, 9 ca biên, giả định G1–G5 | Chọn bài A | Claude kiểm thứ trong tuần bằng Python (07/12/2026 = thứ Hai, 11/12 = thứ Sáu, 14/12 = thứ Hai). Đối chiếu bảng từ khóa cấm với `cham_ket_qua.py` và sửa bảng cho khớp (script không đếm số câu) |
| Sinh dataset ([2-dataset.csv](2-dataset.csv)) | Claude viết 19 ca mới A07–A25 và ground truth, giữ 6 ca mẫu A01–A06 | Yêu cầu làm | Claude chạy script kiểm mọi `time` có trong lịch đúng chiều và `missing` khớp đúng các trường trống, đúng thứ tự. `kiem_dataset.py` in `Dataset hợp lệ`. **Hạn chế:** không có Chat Trợ lý riêng sinh dataset; cột "phương án sai" trong [2-dataset-review.md](2-dataset-review.md) là phương án Claude đã cân nhắc rồi loại, không phải output của một chat khác (đã ghi chú trong file) |
| Ca NEEDS_REVIEW, luật G6–G10 | Claude chốt 6 ca cần giả định, thêm luật G6–G10 vào 1-task.md | — | Chưa có người thứ hai soát; các luật này là chỗ v1 bất đồng với ground truth nhiều nhất (A11, A17, A24), nên đưa vào soát chéo |
| Soát chéo 5 ca | Claude soạn tin nhắn gồm đặc tả gốc và 5 input (không đáp án, không G1–G10); so câu trả lời với ground truth, đề xuất quyết định từng ca. Claude từ chối đóng giả bạn cùng bàn hay ghi output ChatGPT vào bảng này | Gửi tin nhắn cho bạn cùng lớp Lê Quân Bảo, dán lại câu trả lời của bạn ấy | 2/5 ca khớp hoàn toàn; 3 ca khác đều ở `intent` (A13, A21, A24). Giữ ground truth theo câu chữ đặc tả, ghi A24 là nhãn chưa ổn định. Soát chéo làm **sau** v1/v2, nên không kịp sửa đặc tả trước khi chạy |
| Vibe check (10 ca) | Claude so 10 output với ground truth, chấm thử theo rubric, rút 9 kiểu hỏng, tách quan sát với giả thuyết | Chạy prompt v1 trên ChatGPT với 5 ca, rồi 5 ca nữa; dán output | Từ vibe check sửa rubric r1 → r2 (luật chép `null`, câu phủ định) → r3 (làm rõ lỗi a, b). Cả hai bản đều commit **trước** v1 |
| Rubric, quality bar, luật quyết định ([3-rubric.md](3-rubric.md)) | Claude viết 4 tiêu chí 0–2, lỗi nghiêm trọng CF1–CF4, ngưỡng bằng số, luật Ship → Revert → Iterate, thử luật bằng 5 kịch bản giả định | Đồng ý và yêu cầu commit | Commit `f7b387c` trước output v1 (commit `de980c9`). Mỗi lỗi C3 chỉ nằm ở một mức, xét mức 0 trước, để tránh lỗi khớp cả mức 0 lẫn 1 |
| Prompt Giám khảo ([judge.md](prompts/judge.md)) | Claude viết, chỉ chấm C3; C1, C2, C4 chấm bằng luật | Chạy Giám khảo trên ChatGPT cho v1 và v2 | Kiểm bằng 8 nhãn tay ở v1 (khớp 7/8) và 4 ca đọc tay ở v2 (khớp 4/4) |
| Chạy App v1, v2 | Claude tạo 3 lô input (chỉ input) và chép output vào CSV | Chạy mỗi phiên bản trong chat ChatGPT mới, cùng model; dán 3 khối CSV | Giữ output gốc ở `ket-qua/raw/v*-app-goc.csv`. Hai lỗi định dạng đã sửa mà không đổi giá trị: v1 A14 thừa 1 cột trống; v2 A05 có dấu cách trước `"1"` |
| Chấm trường, critical ([tong_hop.py](../scripts/tong_hop.py)) | Claude viết script chấm theo rubric r3: 8 trường, CF3, số câu, ghép điểm Judge | — | Chạy thử trên dữ liệu giả trước khi dùng. Đối chiếu với `cham_ket_qua.py` của khóa: cùng độ chính xác từng trường, cùng số ca đạt phần tự động (v1 7/25, v2 19/25). Kiểm tay 5 dòng v1 (A22, A05, A24, A16, A11): 5/5 đúng |
| Đọc tay lỗi nghiêm trọng | Claude đọc mọi reply bị gắn cờ và các ca nghi CF2/CF4, ghi lý do từng ca ở `ket-qua/raw/v*-kiem-tay.csv` | — | Regex bắt nhầm câu phủ định ở A06, A23 (và "vé đã đặt" ở A22) → đọc tay, không tính lỗi. **Hạn chế:** phần đọc tay này do Claude làm, học viên chưa duyệt từng dòng |
| Nhãn tay kiểm Giám khảo (8 ca) | Claude đề xuất điểm kèm lý do theo rubric; từ chối "giả làm người" chấm | Đọc 8 đề xuất và **đồng ý cả 8** | **Hạn chế:** nhãn không hoàn toàn độc lập: do AI đề xuất, và học viên đã thấy điểm Judge trước khi duyệt. Vẫn ghi lệch A13 (Judge nương tay với lỗi f) |
| Phân tích lỗi v1 ([4-analysis.md](4-analysis.md)) | Claude viết bảng theo tiêu chí và nhóm, 6 nhóm lỗi có mã ca, tách quan sát với giả thuyết | — | Đếm lại số ca trượt chỉ vì `missing` bằng script (7 ca), sửa con số sai trong bản nháp đầu (đã ghi nhầm 10) |
| Prompt v2 ([app-v2.md](prompts/app-v2.md)) | Claude viết, chỉ áp 2 thay đổi nhắm nhóm lỗi L1–L5; không đưa ví dụ từ dataset | Chạy v2 | Thêm ngày "hôm nay" vì v2 chạy ngày 08/12, khác ngày v1 |
| So sánh và quyết định ([5-decision.md](5-decision.md)) | Claude so v1/v2, liệt kê 14 ca cải thiện, 2 ca thụt lùi, áp luật đã commit → **Iterate** | — | Luật lấy nguyên văn từ commit `f7b387c`; không đổi ngưỡng sau khi thấy kết quả |
| Dataset v1.1 | Claude thêm A26–A29 từ 4 lỗi mới của v2, gắn nhãn `[v1.1]`, sửa script để không tính vào so sánh v1/v2 | — | `kiem_dataset.py` vẫn hợp lệ (29 ca); chấm lại v1, v2 vẫn đúng 25 ca, số liệu không đổi |

**Điều học viên cần tự kiểm thêm trước khi nộp:** đọc lại G1–G10 và các dòng đọc tay critical.
