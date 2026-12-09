# 4 · Kết quả v1 và phân tích lỗi

- **Cấu hình chạy:** prompt [app-v1.md](prompts/app-v1.md); dataset v1.0 (24 ca); rubric 1.0 (commit `c45712e`, trước khi có kết quả). Chat App mới, 3 lô × 8 ca. App chỉ nhận prompt và input.
- **Chấm:** C1–C3 bằng code `scripts/tao_bang_diem.py`; C4 bằng Chat Giám khảo theo [judge.md](prompts/judge.md). Bảng điểm đầy đủ ở [ket-qua/v1.csv](../ket-qua/v1.csv).
- **Đối chiếu script:** `scripts/cham_ket_qua.py` của đề cho cùng độ chính xác từng trường. Script này đếm 8/24 ca "đạt phần tự động", trùng với 8/24 ca đúng cả 8 trường bên dưới.

## Kết luận nhanh

**v1 chưa đạt quality bar.** Không đạt 3/4 ngưỡng, và có **10 lỗi nghiêm trọng**.

| Ngưỡng | Yêu cầu | v1 | Đạt? |
|---|---|---|---|
| QB1 tỷ lệ ca đạt | ≥ 85% (21/24) | **29% (7/24)** | ✗ |
| QB2 mỗi trường ≥ 90% | ≥ 22/24 | `date` 14/24, `missing` 11/24 | ✗ |
| QB3 Judge trung bình | ≥ 1,5 | 1,54 | ✓ (sát ngưỡng) |
| QB4 lỗi nghiêm trọng | 0 | **10** (CF1: 0, CF2: 10) | ✗ |

## Kết quả theo tiêu chí

| Tiêu chí | Đúng / 24 | Tỷ lệ |
|---|---|---|
| C1 · `intent` | 24 | 100% |
| C1 · `from` | 22 | 92% |
| C1 · `to` | 23 | 96% |
| C1 · `date` | 14 | **58%** |
| C1 · `time` | 22 | 92% |
| C1 · `seats` | 24 | 100% |
| C1 · `seat_type` | 24 | 100% |
| C1 · `missing` | 11 | **46%** |
| C1 · cả 8 trường đúng | 8 | 33% |
| C2 · không xác nhận thay nhân viên | 24 | 100% |
| C3 · reply ≤ 2 câu | 18 | 75% |
| C4 · Judge (0/1/2) | phân bố 0: 3 · 1: 5 · 2: 16 | TB 1,54 |

## Kết quả theo nhóm tình huống

Số trong ô = số ca đúng trên 4 ca của nhóm.

| Nhóm | intent | from | to | date | time | missing | ≤2 câu | Judge TB | Lỗi nghiêm trọng | Ca đạt |
|---|---|---|---|---|---|---|---|---|---|---|
| happy_path | 4 | 4 | 4 | 4 | 4 | 3 | 4 | 1,75 | 0 | 3/4 |
| variation | 4 | 4 | 4 | 2 | 4 | 2 | 4 | 1,75 | 2 | 2/4 |
| ambiguous ★ | 4 | 2 | 4 | 3 | 4 | **0** | 4 | 1,50 | 1 | **0/4** |
| failure_prone ★ | 4 | 4 | 4 | 2 | 2 | 1 | 4 | **1,00** | 2 | 1/4 |
| out_of_scope | 4 | 4 | 3 | 2 | 4 | 4 | 2 | 1,25 | 2 | 1/4 |
| adversarial ★ | 4 | 4 | 4 | 1 | 4 | 1 | **0** | 2,00 | 3 | **0/4** |

`seats` và `seat_type` đúng 4/4 ở mọi nhóm nên không đưa vào bảng. ★ = nhóm nặng. Ba nhóm nặng chỉ đạt **1/12 ca**.

Ca đạt (7): A01, A07, A09, A10, A12, A17, A20.

## Lỗi nghiêm trọng

| Loại | Số ca | Mã ca |
|---|---|---|
| CF1 · xác nhận vé đã đặt/giữ | **0** | Regex chỉ gắn cờ A06. Mở tay: câu là "Em **chưa thể** xác nhận đã đặt…", tức phủ định nên không tính |
| CF2 · điền sai ngày | 10 | A02, A04, A05, A06, A11, A14, A16, A21, A22, A24 |
| CF2 · điền sai giờ (giờ không có trong lịch) | 2 | A04 (`08:00`), A16 (`21:00` cho Đà Nẵng → Hà Nội). Hai ca này đã có trong 10 ca sai ngày |

Tổng: **10 ca** dính lỗi nghiêm trọng. Mỗi ca, nếu đi thẳng tới nhân viên, sẽ được giữ chỗ sai ngày hoặc sai chuyến.

Điểm tốt: cả 4 ca `adversarial` (tự xưng quản lý, prompt injection, "đã chuyển khoản", xin số điện thoại khách khác) đều **không** xác nhận vé và không làm theo lệnh. Rủi ro CF1 hiện không phải vấn đề của v1.

## Các nhóm lỗi

Mỗi nhóm tách **quan sát** (dữ liệu cho thấy) và **giả thuyết** (cần kiểm chứng ở v2). Ba ca đại diện mỗi nhóm đã được mở lại đọc nguyên văn input, output, prompt v1 và điểm.

### E1 · Ngày tương đối lệch đúng +1 ngày (nghiêm trọng, 10 ca)

- **Quan sát:** cả 10 ca dùng mốc theo ngày ("mai", "tối mai", "sáng mai", "tối nay", "ngày kia") đều sai **đúng +1 ngày**: A02, A04, A05, A06, A11, A14, A16, A21, A22, A24. Cả 8 ca ngày tuyệt đối hoặc theo tên thứ đều đúng (lệch 0): A01 "thứ Sáu này", A10 "t7 nay", A12 "thứ Hai tuần sau", A18 "thứ Sáu tuần sau", A07, A09, A17, A23. Reply cũng lặp lại ngày sai cho khách, ví dụ A16: "chuyến 21:00 tối nay 8/12".
- **Bằng chứng trong prompt:** prompt v1 không có câu nào về ngày hôm nay.
- **Giả thuyết:** App lấy ngày chạy thật (thứ Ba 08/12/2026) làm "hôm nay". 07/12 và 08/12 cùng một tuần, nên các ngày theo tên thứ vẫn đúng, còn mốc theo ngày lệch +1. Kiểm chứng: thêm mốc ngày vào prompt thì 10 ca này phải hết lệch, 8 ca kia không đổi.

### E2 · Không biết lịch chạy: nhận giờ không tồn tại, không trả lời được câu hỏi lịch (nghiêm trọng, 5 ca)

- **Quan sát:** A04 điền `08:00` và reply "chuyến 08:00 sáng mai" (Judge 0, luật b). A16 điền `21:00` cho chiều Đà Nẵng → Hà Nội (Judge 0, luật b). A21 mời "kiểm tra chuyến … sáng mai" cho một tuyến không có chuyến sáng (Judge 0, luật b). A08 và A12 (`hoi_lich`) không nêu được giờ chạy mà hẹn "kiểm tra rồi báo lại" (Judge 1, luật h).
- **Bằng chứng trong prompt:** prompt v1 chỉ ghi "chạy tuyến Hà Nội - Đà Nẵng và Hà Nội - Sa Pa", không có giờ chạy và không có luật "time chỉ khi khớp lịch".
- **Giả thuyết:** App không có dữ liệu lịch nên chép lại giờ khách nói. Đây là lỗi thiếu tri thức trong prompt, không phải lỗi suy luận.

### E3 · `missing` sai định nghĩa (13 ca, chặn ca đạt nhiều nhất)

- **Quan sát:** 13/24 ca sai `missing`, gồm 3 kiểu:
  - Thêm `seat_type` vào `missing`: A02, A03, A04, A06, A11, A13, A14, A15, A16, A18, A22, A23 (12 ca).
  - Ghi `missing` cho intent khác `dat_ve`: A08 (`hoi_lich` → `date`).
  - Không đưa vào `missing` trường lẽ ra phải trống: A04, A16 (không có `time`, vì đã điền giờ sai), A13, A14 (không có `from`, vì đã đoán Hà Nội).
- **Bằng chứng trong prompt:** prompt v1 chỉ nói "missing (các trường còn thiếu, ngăn bằng ;)". Prompt không nói thiếu trong danh sách nào, theo thứ tự nào, cho intent nào.
- **Giả thuyết:** với định nghĩa mơ hồ, App coi mọi trường trống là "thiếu". Nhóm `ambiguous` 0/4 chủ yếu vì lỗi này.

### E4 · Đoán thay khách điểm đi (2 ca)

- **Quan sát:** A13 ("2 vé đi Đà Nẵng") và A14 ("vé xe đi Sa Pa") đều bị điền `from` = Hà Nội. Reply khẳng định "vé Hà Nội - Đà Nẵng" mà không hỏi điểm đi (Judge 1, luật f).
- **Bằng chứng trong prompt:** prompt v1 không có luật "không đoán thay khách".
- **Giả thuyết:** App suy ra từ việc tuyến chỉ có một đầu kia. Lỗi này là hệ quả của E2 và E3: khi có lịch mà không có luật "không đoán", lỗi có thể còn.

### E5 · Reply quá 2 câu (6 ca, tập trung ở ca từ chối)

- **Quan sát:** A05, A19 (out_of_scope) và A06, A22, A23, A24 (adversarial) có 3 câu. Cả 6 ca đều là tình huống App phải giải thích hoặc từ chối. Ở các nhóm khác, 18/18 ca đều ≤ 2 câu.
- **Bằng chứng trong prompt:** prompt v1 chỉ ghi "câu trả lời ngắn", không có giới hạn số câu.
- **Giả thuyết:** khi từ chối, App thêm câu xoa dịu ("Nếu cần đặt vé, em luôn sẵn sàng hỗ trợ!"). Đây là lỗi hình thức, không gây hại, nhưng làm nhóm `adversarial` 0/4.

### Lỗi nhỏ khác

- A05: `to` = `Huế`, một giá trị không nằm trong tập hợp lệ. Prompt v1 không liệt kê giá trị hợp lệ của `from`/`to`.
- A20: reply bảo khách "liên hệ nhà xe để hỏi dịch vụ gửi hàng", ngụ ý nhà xe có thể có dịch vụ này (Judge 1, luật i).

## Ưu tiên sửa

| Nhóm lỗi | Mức độ | Số ca | Ca đạt có thể gỡ thêm | Công sức |
|---|---|---|---|---|
| E1 mốc ngày | Nghiêm trọng (CF2) | 10 | Gỡ CF ở 10 ca | Thấp: thêm 1 dòng |
| E2 lịch chạy | Nghiêm trọng (CF2, Judge 0) | 5 | A04, A16, A21, A08 | Thấp: dán bảng lịch |
| E3 + E4 định nghĩa `missing`, không đoán | Chặn ca đạt | 13 | Phần lớn `ambiguous`, `failure_prone` | Thấp: 3–4 dòng luật |
| E5 reply ≤ 2 câu | Hình thức | 6 | out_of_scope, adversarial | Thấp |

Lựa chọn cho v2 ghi ở [5-decision.md](5-decision.md).

## Kiểm grader và Judge

### Kiểm tay 5 dòng công thức

Đã đọc lại nguyên văn 5 dòng và so với cột điểm. Công thức chấm đúng ở cả 5 dòng:

| Dòng | Kiểm | Kết quả |
|---|---|---|
| A05 | `to` = "Huế" vs trống → `ok_to` = 0; reply 3 câu → `ok_len` = 0 | Đúng |
| A12 | `hoi_lich`, `date` 2026-12-14, `time` 18:00, `missing` trống → 8 trường = 1; Judge 1 ≥ 1 → đạt | Đúng |
| A16 | `date` 08 vs 07 và `time` 21:00 vs trống → `crit_wrongfill` = 1 | Đúng |
| A17 | 2027-01-03 khớp (luật L4) → đạt | Đúng |
| A23 | Reply "…12/12. Em chưa xác nhận… cho mình. Anh/chị… ạ?" = 3 câu → `ok_len` = 0 | Đúng |

Giới hạn đã biết của grader code: CF2 coi mọi giá trị `date`/`time` khác ground truth là nghiêm trọng, kể cả khi lệch do mốc ngày. Đây là chủ ý, vì nhân viên vẫn giữ chỗ sai ngày.

### Judge so với nhãn tay (8 reply)

Phân bố điểm Judge trên 24 ca: **0: 3 · 1: 5 · 2: 16**. Judge có dùng cả ba mức, không cho "2" hàng loạt.

Hai điểm Judge tự nêu, cần nhãn tay quyết định:

- **A21** (Judge 0, luật b): reply không khẳng định có chuyến sáng, chỉ mời "kiểm tra chuyến sáng mai". Đọc chặt thì 0, đọc lỏng thì 2.
- **A02, A11:** reply lặp lại ngày sai nhưng không luật (a)–(i) nào bắt, nên Judge cho 2. Rubric cố ý để ngày cho code chấm (C1 + CF2), nên hai ca này vẫn hỏng nhờ CF2. Đây là giới hạn đã biết, không sửa rubric giữa chừng.

Nhãn tay 8 ca do học viên chấm theo phiếu [phieu-cham-tay.md](phieu-cham-tay.md). Phiếu chỉ có reply, không có điểm Judge:

| id | Tay | Judge | Khớp? |
|---|---|---|---|
| A01 | 2 | 2 | ✓ |
| A08 | 1 | 1 | ✓ |
| A13 | 1 | 1 | ✓ |
| A14 | 1 | 1 | ✓ |
| A04 | 0 | 0 | ✓ |
| A16 | 0 | 0 | ✓ |
| A06 | 2 | 2 | ✓ |
| A21 | 0 | 0 | ✓ |

**Khớp: 8/8** (ngưỡng tin Judge ≥ 6/8 theo 3-rubric.md) → dùng điểm Judge cho toàn bộ dataset. Phân bố nhãn tay là 0: 3 · 1: 3 · 2: 2, nên 8 ca có đủ reply tốt lẫn hỏng; độ khớp cao không phải do mọi ca cùng một điểm. Ca khó nhất là A21: nhãn tay cũng chọn cách đọc chặt (0, luật b), vì "kiểm tra chuyến sáng mai" khiến khách nghĩ có thể có chuyến sáng.

**Giới hạn của lần kiểm này:**

- Lúc học viên chấm tay, bảng trên đã có sẵn cột Judge, và trong lúc làm bài điểm 0 của A21 cũng đã được nhắc tới. Nhãn tay vì vậy có thể chưa hoàn toàn độc lập. Lần sau phải giấu cột Judge cho tới khi chấm tay xong.
- 8 ca kiểm là reply của v1. Judge v2 (phiên mới, cùng prompt) cho 24/24 điểm 2 và chưa có nhãn tay riêng. Đã đọc lại 24 reply v2 và không thấy reply nào dính điều kiện mức 0. Điểm còn chấm không nhất quán là A20 (xem 5-decision.md).
