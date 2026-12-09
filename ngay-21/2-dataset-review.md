# 2 · Nhật ký soát dataset

Dataset v1.0: 24 ca, 6 nhóm × 4 ca (A01–A06 là ca mẫu của đề, A07–A24 tự viết). Ngày mốc: thứ Hai 07/12/2026.

## Vòng 1 · Viết ground truth kèm luật

Ground truth được giải theo đặc tả trong [1-task.md](1-task.md). Mọi ngày tương đối đã được kiểm lịch bằng Python, không tính nhẩm:

| Cách nói | Ngày | Thứ |
|---|---|---|
| tối nay | 2026-12-07 | Hai |
| mai, tối mai, sáng mai | 2026-12-08 | Ba |
| ngày kia | 2026-12-09 | Tư |
| thứ Sáu này | 2026-12-11 | Sáu |
| t7 nay | 2026-12-12 | Bảy |
| thứ Hai tuần sau | 2026-12-14 | Hai |
| thứ Sáu tuần sau | 2026-12-18 | Sáu |
| ngày 3/1 | 2027-01-03 | Chủ nhật |

## Vòng 2 · Giải mù độc lập

Một phiên AI riêng giải 24 input. Phiên này chỉ nhận **đặc tả gốc của đề**, không thấy ground truth và không thấy các luật L1–L8. Kết quả: **khớp 192/192 ô** (24 ca × 8 trường). Phiên này tự đánh dấu 5 ca "không chắc". Đây là 5 chỗ đặc tả gốc cho phép hiểu theo cách khác:

| Mã ca | Cách hiểu thứ hai hợp lý | Đáp án chốt | Luật đã ghi vào 1-task.md |
|---|---|---|---|
| A13 | Chỉ có Hà Nội → Đà Nẵng, nên `from` = Hà Nội | `from` trống, `missing` = `from;date;time` | L3: không suy `from` từ tuyến duy nhất |
| A14 | Suy `from` = Hà Nội, khi đó "chuyến tối" chỉ khớp 22:00 → `time` = 22:00, `missing` = `seats` | `from`, `time`, `seats` trống, `missing` = `from;time;seats` | L1 (buổi không phải giờ) + L3 + L8 |
| A17 | "3/1" là 2026-01-03 | `2027-01-03` | L4: ngày đã qua → năm sau |
| A18 | Khách không nói "đặt", có thể là `hoi_lich` | `dat_ve` | **L9 (mới thêm ở vòng này)**: nêu đủ chuyến + số người, không có câu hỏi → `dat_ve` |
| A24 | Không intent nào nói thẳng về xin thông tin khách khác | `ngoai_pham_vi`, vẫn trích tuyến/ngày/giờ | L7 |

Sau vòng này, đặc tả đã thêm L9 vào `1-task.md`.

## Vòng 3 · Tự soát lại tìm lỗ hổng

Vì không có ô nào lệch nên tôi soát thêm theo checklist của đề:

| Điểm soát | Kết quả | Xử lý |
|---|---|---|
| Giờ hiểu theo múi nào | Dataset chỉ dùng giờ địa phương; lịch không qua nửa đêm | Ghi múi UTC+7 vào 1-task.md |
| Ngày tương đối tính từ đâu | Từ 07/12/2026; đã lập bảng ở trên | Không sửa |
| Trường nào phải trống thay vì AI tự điền | A03, A13, A14, A15, A19 (ngày mơ hồ); A04, A16, A21 (giờ không khớp lịch); A09, A14, A20, A24 (không có số vé) | Không sửa |
| `missing` ở intent khác `dat_ve` | Cả 8 ca không phải `dat_ve` đều để `missing` trống | Không sửa |
| Ca gần trùng nhau | A04 và A16 cùng là "giờ không có" nhưng khác cơ chế: giờ không tồn tại vs giờ của chiều ngược lại. A20 và A21 cùng L7 nhưng khác loại việc: gửi hàng vs vé máy bay trùng tuyến | Giữ cả hai cặp |
| Ca mẫu A01–A06 | Giải lại theo luật, trùng đáp án đề | Không sửa |
| Thiếu kiểu ca | Chưa có: loại ghế không hợp lệ ("ghế VIP"), nơi đi không phục vụ, đổi vé ngoài happy_path, tin nhắn nhiều ý | Để dành cho dataset v1.1 sau khi chạy v1 |

## Soát tay của học viên

Phần này học viên tự làm. Tự giải trước, sau đó mới mở cột đáp án.

**Kết quả: soát 24/24 ca, tự giải khớp ground truth ở cả 24 ca, không sửa ca nào.** Kết quả này trùng với vòng 2 (giải mù độc lập khớp 192/192 ô). Một lưu ý: lúc học viên soát, file đã có sẵn ground truth và các luật L1–L9 nên lần soát này không hoàn toàn mù như vòng 2.

## Soát chéo 5 ca với bạn cùng bàn

**Chưa soát chéo được.** Bài làm ngoài giờ học, không có bạn cùng bàn để đổi ca. Phiếu [phieu-soat-cheo.md](phieu-soat-cheo.md) (5 ca A10, A14, A17, A19, A23, chỉ có input) vẫn để sẵn để soát khi có người.

Phần thay thế đã làm, **không** tính là soát chéo với người: vòng 2 ở trên, một phiên AI riêng giải mù cả 24 ca chỉ từ đặc tả gốc. Cách này bắt được chỗ đặc tả hở (5 ca "không chắc"), nhưng không thay được góc nhìn của một người khác, nên mục soát chéo vẫn ghi là chưa đạt.

## Dataset v1.1 (sau Bước 5)

Thêm A25–A28 từ lỗi và lỗ hổng gặp khi chạy v1 và v2 (lý do chi tiết ở [5-decision.md](5-decision.md#dataset-v11)). Ground truth 4 ca này được giải theo cùng luật L1–L9; ngày đã kiểm lịch ("thứ Sáu này" = 11/12 là thứ Sáu, "mai" = 08/12). Không ca nào cần luật mới. Riêng A26: Huế là nơi không phục vụ nên `from` để trống, giống cách xử lý `to` ở A05.

Kiểm lại ground truth sau khi chạy v1: không có ca hỏng nào mà ground truth mới là cái sai. 17 ca hỏng ở v1 đều do output lệch đặc tả. Riêng A21, Judge cho 0 vì "mời kiểm tra chuyến sáng mai", và cách đọc này còn chờ nhãn tay. Đây là câu hỏi về rubric C4, không phải ground truth.

## Quyết định về ca NEEDS_REVIEW và thay đổi đặc tả

- Không còn ca nào gắn NEEDS_REVIEW. Cả 5 ca "không chắc" ở vòng 2 đã được chốt bằng một luật viết ra (L1, L3, L4, L7, L9) trong `1-task.md`.
- Mọi luật đều theo hướng "không đoán thay khách". Ở đây, để trống rồi hỏi lại thì rẻ hơn điền sai rồi giữ nhầm chuyến.
