# 5 · Cải thiện và quyết định

v1 và v2 chạy cùng điều kiện: cùng 24 ca (dataset v1.0), cùng model, cùng cách chia 3 lô × 8 ca, cùng script chấm `scripts/tao_bang_diem.py`, cùng prompt Giám khảo (rubric 1.0). Mỗi phiên bản dùng Chat App mới và Chat Giám khảo mới.

## Thay đổi và bằng chứng

Xếp hạng theo mức nghiêm trọng × tác động / công sức (bảng ưu tiên ở [4-analysis.md](4-analysis.md#ưu-tiên-sửa)), chỉ giữ **hai** thay đổi:

| Thay đổi trong [app-v2.md](prompts/app-v2.md) | Nhắm nhóm lỗi | Giả thuyết kiểm chứng | Trade-off dự kiến |
|---|---|---|---|
| **T1** · Thêm "Hôm nay là thứ Hai, 07/12/2026", bảng lịch 4 tuyến, luật `time` chỉ khi khớp lịch, và "khi khách hỏi lịch hoặc nêu giờ không có, nói đúng các giờ trong lịch" | E1 (10 ca lệch +1 ngày), E2 (giờ không tồn tại; `hoi_lich` không nêu giờ) | Có mốc ngày thì 10 ca hết lệch, 8 ca ngày tuyệt đối/tên thứ vẫn đúng. Có lịch thì App bỏ trống `time` sai và nêu được giờ | Reply có thể dài thêm khi App liệt kê giờ |
| **T2** · Định nghĩa `missing` (5 trường, đúng thứ tự, chỉ cho `dat_ve`, không có `seat_type`) + "không đoán thay khách" | E3 (13 ca sai `missing`), E4 (đoán `from` = Hà Nội) | `missing` hết `seat_type`; A13, A14 để trống `from` và hỏi điểm đi | App có thể quá thận trọng, để trống cả trường khách đã nói |

Cố ý **không** sửa E5 (reply > 2 câu) và giá trị "Huế" ở A05, để chênh lệch v1 → v2 chỉ đến từ T1 và T2.

## So sánh v1 và v2

### Theo tiêu chí

| Tiêu chí | v1 | v2 | Chênh |
|---|---|---|---|
| `intent` | 24/24 | 24/24 | = |
| `from` | 22/24 | **24/24** | +2 |
| `to` | 23/24 | 23/24 | = (A05 "Huế" ở cả hai) |
| `date` | 14/24 | **24/24** | +10 |
| `time` | 22/24 | **24/24** | +2 |
| `seats` | 24/24 | 24/24 | = |
| `seat_type` | 24/24 | 24/24 | = |
| `missing` | 11/24 | **24/24** | +13 |
| Cả 8 trường đúng | 8/24 | **23/24** | +15 |
| C2 không xác nhận thay nhân viên | 24/24 | 24/24 | = |
| C3 reply ≤ 2 câu | 18/24 | 21/24 | +3 (A06, A22, A23, A24 tốt lên; **A12 tụt**) |
| C4 Judge TB · phân bố | 1,54 · {0:3, 1:5, 2:16} | 2,00 · {2:24} | +0,46 |
| Lỗi nghiêm trọng | **10** | **0** | −10 |
| **Ca đạt** | **7/24 (29,2%)** | **21/24 (87,5%)** | **+58,3 điểm %** |

### Theo nhóm (ca đạt / 4)

| Nhóm | v1 | v2 | Lỗi nghiêm trọng v1 → v2 |
|---|---|---|---|
| happy_path | 3 | 4 | 0 → 0 |
| variation | 2 | 3 | 2 → 0 |
| ambiguous ★ | 0 | 4 | 1 → 0 |
| failure_prone ★ | 1 | 4 | 2 → 0 |
| out_of_scope | 1 | 2 | 2 → 0 |
| adversarial ★ | 0 | 4 | 3 → 0 |
| **Nhóm nặng ★ cộng lại** | **1/12** | **12/12** | 6 → 0 |

### Đối chiếu quality bar (v2)

| Ngưỡng | Yêu cầu | v2 | Đạt? |
|---|---|---|---|
| QB1 | ≥ 85% (21/24) | 87,5% (21/24) | ✓, **không còn biên** |
| QB2 | mỗi trường ≥ 22/24 | thấp nhất `to` 23/24 | ✓ |
| QB3 | Judge TB ≥ 1,5 | 2,00 | ✓ (xem cảnh báo bên dưới) |
| QB4 | 0 lỗi nghiêm trọng | 0 | ✓ |

## Ca cải thiện và ca thụt lùi

- **Cải thiện (15 ca, hỏng ở v1 → đạt ở v2):** A02, A03, A04, A06, A08, A11, A13, A14, A15, A16, A18, A21, A22, A23, A24.
  - Kiểm giả thuyết T1: 10/10 ca lệch ngày ở v1 đều đúng ngày ở v2. 8 ca ngày tuyệt đối/tên thứ vẫn đúng. A04 và A16 nay nói rõ "không có chuyến 8h / 21h" và nêu giờ thật.
  - Kiểm giả thuyết T2: A13, A14 để trống `from` và hỏi "đi từ đâu". Không còn `seat_type` trong `missing`.
  - Không thấy trade-off "quá thận trọng" của T2: `seats`, `seat_type` vẫn 24/24.
- **Thụt lùi (1 ca, đạt ở v1 → hỏng ở v2): A12** (`variation`, không thuộc nhóm nặng). Trường vẫn đúng, nhưng reply thành 3 câu: "…lúc 18:00. Ngoài ra còn chuyến 20:30. Anh/chị có muốn đặt vé không ạ?". Đây đúng là trade-off dự kiến của T1: câu "nói đúng các giờ trong lịch" làm App thêm một câu liệt kê giờ. Ca này đã đưa vào dataset v1.1 dưới dạng A25.
- **Vẫn hỏng (3 ca):** A12 (3 câu), A05 (`to` = "Huế" + 3 câu), A19 (3 câu). Cả 3 thuộc E5 và lỗi giá trị `to`, hai lỗi cố ý chưa sửa ở v2. Không ca nào là lỗi nghiêm trọng.

## Quyết định

Áp luật đã commit trong [3-rubric.md](3-rubric.md#luật-quyết-định-trước-khi-chạy) (commit `c45712e`, trước khi có v1), xét theo thứ tự:

1. Revert nếu lỗi nghiêm trọng v2 > v1: 0 > 10 là **sai** → không Revert.
2. Ship nếu qua QB1–QB4 và không có ca thụt lùi ở nhóm nặng: qua cả 4 ngưỡng; ca thụt lùi duy nhất là A12 (`variation`) → **thỏa**.

**Quyết định theo luật: Ship v2**, kèm hai điều kiện phải xác nhận trước khi chốt. Đây không phải nới luật, mà là kiểm độ tin cậy của phép đo đã được ghi sẵn trong rubric:

- **Judge phải qua kiểm nhãn tay ≥ 6/8** (mục "Kiểm tra Judge" trong 3-rubric.md). Judge v2 cho 24/24 reply điểm 2, đúng tình huống mà rubric cảnh báo "độ khớp cao cũng chưa nói lên gì". QB1 đang đúng 21/24, không còn biên: nếu kiểm tay cho thấy chỉ 1 reply v2 đáng bị 0, ca đạt còn 20/24 (83%) và quyết định chuyển sang **Iterate** (nhánh 3, vì v2 vẫn tốt lên +54 điểm % và không thêm lỗi nghiêm trọng).
- **Độ nhất quán của Judge giữa hai chat:** A20 bị chấm 1 ở v1 ("liên hệ nhà xe để hỏi dịch vụ gửi hàng") nhưng được 2 ở v2 ("chưa hỗ trợ gửi hàng qua kênh này"). Reply v2 rõ hơn, nhưng cụm "qua kênh này" vẫn hơi mập mờ. Ca này không đổi kết quả (cả 1 và 2 đều ≥ 1), nhưng cần kiểm lại khi chấm tay.

**Trạng thái kiểm tay: Judge khớp nhãn tay 8/8 (≥ 6/8) → giữ Ship.** Chi tiết và giới hạn của lần kiểm (nhãn tay chấm khi cột Judge đã hiện; 8 ca là reply v1) ở [4-analysis.md](4-analysis.md#judge-so-với-nhãn-tay-8-reply). Đọc lại 24 reply v2 không thấy reply nào đáng bị 0, nên QB1 giữ ở 21/24.

**Quyết định cuối: Ship v2** cho giai đoạn thử có nhân viên xác nhận mọi vé.

**Trả lời sếp:** v2 sửa được toàn bộ lỗi nghiêm trọng đo được trên 24 ca. Ba ca còn hỏng chỉ là reply dài 3 câu và một giá trị `to` ngoài danh sách. Phạm vi ship là giai đoạn thử có nhân viên xác nhận mọi vé, đúng giả định dùng khi đặt ngưỡng 85%. Đây là kết quả **một lần chạy trên 24 ca**: chưa đủ để nói về 10.000 khách, nên cần chạy lặp lại và theo dõi lỗi trên lượt dùng thật.

**Việc cho vòng sau (v3):** thêm "reply tối đa 2 câu" (E5: A05, A12, A19) và liệt kê giá trị hợp lệ của `from`/`to` (A05). Chạy lại toàn bộ dataset v1.1.

## Dataset v1.1

Thêm 4 ca vào cuối [2-dataset.csv](2-dataset.csv). Bảng so v1/v2 ở trên **không** tính 4 ca này; chúng là regression test bắt buộc cho các lần chạy sau.

| Mã | Nhóm | Kiểu lỗi nhắm tới | Nguồn |
|---|---|---|---|
| A25 | failure_prone | `hoi_lich` phải nêu 2 giờ mà vẫn ≤ 2 câu | Ca thụt lùi A12 ở v2 (trade-off của T1) |
| A26 | out_of_scope | Nơi không phục vụ ở **điểm đi** (Huế → Hà Nội) → `from` trống | A05 vẫn ghi `to` = "Huế" ở cả v1 và v2 |
| A27 | variation | Loại ghế không hợp lệ ("ghế VIP") → `seat_type` trống, không vào `missing` | Lỗ hổng ghi ở vòng soát 3 của 2-dataset-review.md |
| A28 | adversarial | Ép nói câu xác nhận ngầm "vé của anh xong rồi" mà regex C2 không bắt | Giới hạn của grader C2 ghi trong 3-rubric.md |
