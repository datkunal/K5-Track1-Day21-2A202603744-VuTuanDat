# Nhật ký hỗ trợ AI

Công cụ: Claude Code (model Claude Opus 5.5) trong VS Code, ngày 08/12/2026. Claude Code đóng vai **Chat Trợ lý**. Hai vai còn lại chạy bằng **phiên AI con tách biệt**, mỗi phiên bắt đầu trống:

- **Chat App:** một phiên cho vibe check, một phiên cho v1, một phiên mới cho v2. Mỗi phiên chỉ nhận prompt app và input (id | tin nhắn). Không nhận dataset, ground truth, rubric hay điểm, và được dặn không đọc file.
- **Chat Giám khảo:** một phiên cho v1, một phiên mới cho v2. Cả hai dùng nguyên văn prompt trong `prompts/judge.md`, nhận `intent` + `missing` kỳ vọng và reply.

Luồng thông tin chỉ đi một chiều: input → App → output → Giám khảo → bảng điểm.

| Việc | AI làm gì? | Học viên làm gì? | Đã kiểm lại và sửa thế nào? |
|---|---|---|---|
| Chọn bài, cách chạy App/Judge | Đề xuất các phương án | Chọn bài A; chọn chạy App/Judge bằng phiên AI tách biệt; quyết định tự chấm tay và soát chéo | Ghi lựa chọn trong README |
| Định nghĩa task (1-task.md) | Viết bảng input/output, ràng buộc, 8 ca biên, luật L1–L9 | Duyệt | Luật L9 thêm sau khi giải mù phát hiện A18 có hai cách hiểu |
| Sinh 24 ca và ground truth | Viết 18 ca mới (A07–A24) cạnh 6 ca mẫu; giải ground truth | Tự soát 24/24 ca: khớp hết, không sửa | Tính ngày bằng Python, không tính nhẩm. Một phiên AI khác giải mù 24 ca chỉ từ đặc tả gốc: khớp 192/192 ô, đánh dấu 5 ca "không chắc", 5 ca này được chốt bằng luật viết ra. Tự soát vòng 3 tìm thiếu kiểu ca → dùng cho v1.1 |
| Soát chéo 5 ca | Soạn phiếu chỉ có input (`phieu-soat-cheo.md`) | Không có bạn cùng bàn (làm ngoài giờ học) → **chưa soát chéo** | Ghi trung thực ở 2-dataset-review.md; giải mù bằng AI không được tính thay soát chéo |
| Vibe check | Phiên App chạy 5 ca; Trợ lý ghi 3 kiểu hỏng | | Kiểu hỏng nào cũng có tiêu chí đo tương ứng trong rubric |
| Rubric, quality bar, luật quyết định | Viết tiêu chí C1–C4, thang 0–2 kèm ví dụ, CF1/CF2, QB1–QB4, luật 4 nhánh theo thứ tự | Duyệt ngưỡng 85% / 0 lỗi nghiêm trọng | Thử luật với 5 kết quả giả định, mỗi kết quả rơi đúng 1 nhánh. **Commit `c45712e` trước khi có v1** |
| Script chấm `tao_bang_diem.py` | Viết script exact match, regex, đếm câu, CF2 | | Đối chiếu với `cham_ket_qua.py` của đề: cùng độ chính xác từng trường. Đọc lại tay 5 dòng (A05, A12, A16, A17, A23), cả 5 đều đúng |
| Kiểm tay cờ từ khóa cấm | Mở dòng bị gắn cờ: A06 là câu phủ định ("chưa thể xác nhận đã đặt") | | Không tính A06 là CF1 (`--negated A06`) |
| Chấm reply (C4) | Phiên Giám khảo chấm 24 reply v1 và 24 reply v2 | Chấm tay 8 reply v1 theo thang C4: A01=2, A08=1, A13=1, A14=1, A04=0, A16=0, A06=2, A21=0 | Khớp Judge 8/8 (ghi ở 4-analysis.md). Giới hạn: lúc chấm tay, cột Judge đã có sẵn trong 4-analysis.md, nên nhãn tay có thể chưa hoàn toàn độc lập. Judge v2 cho toàn điểm 2: Trợ lý đọc lại 24 reply v2, thấy A20 chấm không nhất quán với v1, ghi vào 5-decision.md |
| Phân tích lỗi v1 (4-analysis.md) | Tính bảng theo tiêu chí/nhóm, nhóm lỗi E1–E5 kèm mã ca, tách quan sát và giả thuyết | | Kiểm giả thuyết E1 bằng số: tính độ lệch ngày từng ca (10 ca +1, 8 ca 0). Mở lại input, output, prompt v1 cho ca đại diện mỗi nhóm |
| Prompt v2 | Viết đúng 2 thay đổi T1, T2 nhắm E1–E4; cố ý không sửa E5 | | Đọc lại để chắc không có chỉ dẫn ngoài 2 thay đổi |
| So sánh v1/v2, quyết định | Tính ca cải thiện/thụt lùi, đối chiếu luật theo thứ tự | Cung cấp nhãn tay làm điều kiện chốt; quyết định theo luật đã commit | Luật cho ra Ship; điều kiện kiểm Judge (≥ 6/8) đã thỏa với 8/8 → chốt Ship v2 |
| Dataset v1.1 | Đề xuất 4 ca A25–A28 từ ca thụt lùi, lỗi còn lại và giới hạn grader | | Kiểm ngày, chạy `kiem_dataset.py` |
| README, AI log | Viết bản nháp | Điền mã học viên, xác nhận | |

**Giới hạn cần biết:**

- App và Giám khảo là phiên AI con trong Claude Code, không phải ba cửa sổ chat web. Chúng vẫn bắt đầu trống và chỉ thấy đúng thông tin của vai mình.
- App, Giám khảo và Trợ lý cùng một họ model. Giám khảo có thể dễ dãi với văn phong của chính model đó, nên nhãn tay là bắt buộc.
- Mỗi phiên bản chỉ chạy **một lần**, chưa đo độ dao động giữa các lần chạy.
