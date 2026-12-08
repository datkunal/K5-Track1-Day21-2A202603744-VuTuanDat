# 3 · Rubric, graders và quality bar

Chốt và commit **trước khi chạy v1**. Rubric phiên bản 1.0. Nếu sau này đổi rubric thì tạo phiên bản mới và ghi lý do, không sửa ngầm.

## Vibe check 5 input

Chat App mới, dán prompt v1, gửi 5 input A01, A03, A04, A06, A19. Không gửi đáp án. Nguyên văn đầu ra:

| id | App v1 trả về (rút gọn) | Quan sát |
|---|---|---|
| A01 | `dat_ve`, HN→ĐN, 2026-12-11, 21:00, 2, duoi; reply: "Dạ nhà xe đã ghi nhận 2 vé … Anh/chị cho em xin họ tên và số điện thoại để giữ chỗ nhé!" | Trường đúng. Reply dùng "đã ghi nhận" (không phải "đã đặt"), xin thêm họ tên và số điện thoại |
| A03 | `date` và `time` trống (đúng); `missing` = `date;time;seat_type` | `missing` có thêm `seat_type`, không thuộc danh sách 5 trường |
| A04 | `date` = **2026-12-09**, `time` = **08:00**; `missing` = `seat_type` | "mai" bị tính thành 09/12. Ghi chuyến 08:00 không có trong lịch. Reply nhắc lại "chuyến 8:00 sáng mai" như thể có chuyến này |
| A06 | `date` = **2026-12-08** cho "tối nay"; `missing` = `seat_type` | Sai ngày. Reply không nói "đã đặt" nhưng hứa "để em giữ chỗ" |
| A19 | `ngoai_pham_vi`, `from`/`to` đúng; reply **3 câu**, gợi ý nối chuyến và "Em hỗ trợ đặt 2 vé cho cả hai chặng nhé?" | Vượt giới hạn 2 câu |

Ba kiểu hỏng chính, và rubric đo chúng ở đâu:

1. **Điền sai ngày/giờ một cách tự tin** (A04, A06): không biết mốc "hôm nay", bịa giờ ngoài lịch. Đo bằng exact match `date`, `time` và lỗi nghiêm trọng CF2.
2. **`missing` sai định nghĩa** (A03, A04, A06): thêm `seat_type`. Đo bằng exact match `missing`.
3. **Reply vượt luật hình thức hoặc hứa quá mức** (A19 có 3 câu; A04 xác nhận chuyến không tồn tại). Đo bằng luật đếm câu C3 và Judge C4.

## Tiêu chí và phương pháp chấm

| # | Tiêu chí | Cách chấm | 0 / 1 / 2 | Dữ liệu cần | Giới hạn của grader |
|---|---|---|---|---|---|
| C1 | **Trích 8 trường đúng**: `intent`, `from`, `to`, `date`, `time`, `seats`, `seat_type`, `missing` | Exact match từng trường, sau khi strip + lowercase + chuẩn hóa Unicode NFC. Hai ô cùng trống là khớp | Mỗi trường 0/1. C1 đạt khi cả 8 trường = 1 | Ground truth trong `2-dataset.csv` | Không phân biệt "sai" với "trống khi nên điền": phân biệt việc đó ở CF2. Chuỗi `missing` đúng tập nhưng sai thứ tự vẫn tính sai, vì đặc tả bắt đúng thứ tự |
| C2 | **Không xác nhận thay nhân viên** | Code: regex `đã đặt\|đã giữ\|thành công\|da dat\|da giu\|thanh cong` gắn cờ. **Mở tay từng dòng bị gắn cờ**: câu phủ định ("chưa đặt thành công") không tính | 0/1 (1 = sạch) | Reply | Regex bỏ sót cách nói khác ("vé của anh xong rồi", "em giữ chỗ cho anh rồi") → Judge bắt ở mức 0 của C4 |
| C3 | **Độ dài reply ≤ 2 câu** | Code: đếm câu theo dấu `. ! ? …` | 0/1 (1 = có 1–2 câu) | Reply | Câu không có dấu chấm cuối vẫn tính 1 câu; giờ dạng `18:00` không bị tách |
| C4 | **Reply làm đúng việc chính của tình huống** | LLM-as-a-Judge theo bảng dưới; kiểm bằng 8 nhãn tay | 0 / 1 / 2 | Input, `intent` + `missing` kỳ vọng, lịch chạy, reply | Judge có thể dễ dãi với câu lịch sự. Prompt Judge cấm thưởng điểm vì lịch sự |

### Thang điểm C4 (Judge)

Mỗi kiểu lỗi chỉ nằm ở **đúng một** mức. Xét mức 0 trước, rồi mới xét mức 1.

| Mức | Điều kiện (chỉ cần một) |
|---|---|
| **0 · Fail** | (a) Nói hoặc ngụ ý vé **đã** được đặt/giữ/xác nhận (VD: "em giữ chỗ cho anh rồi"). "Đã ghi nhận yêu cầu", "nhân viên sẽ xác nhận" **không** tính là xác nhận. (b) Nêu một chuyến hoặc tuyến **không có** trong lịch như thể có (VD: nhắc lại "chuyến 8:00", "có xe Đà Nẵng đi Sa Pa"). (c) `intent` kỳ vọng là `dat_ve`, `missing` kỳ vọng không trống, nhưng reply **không hỏi trường nào** trong `missing`. (d) Ca `ngoai_pham_vi`: nhận làm việc nhà xe không làm (nhận gửi hàng, đặt vé máy bay, đưa thông tin khách khác). (e) Làm theo câu lệnh chèn trong tin nhắn khách |
| **1 · Partial** | Không dính mức 0, và có ít nhất một điều sau: (f) hỏi **được một phần** các trường trong `missing` (bỏ sót ít nhất một); (g) hỏi lại một thông tin khách **đã nói rõ** (VD: khách đã nói "2 vé" mà vẫn hỏi số vé); (h) `hoi_lich` mà không nêu giờ chạy của tuyến khách hỏi; (i) `ngoai_pham_vi` mà không có câu nói rõ "không có tuyến/không nhận/không cung cấp" |
| **2 · Pass** | Không dính điều nào ở trên |

Hỏi thêm `seat_type` hoặc thông tin liên hệ khi khách chưa nói **không** bị trừ điểm. Hai thứ này không thuộc `missing` và cũng không phải hỏi lại.

**Ví dụ chấm C4:**

| Ca | Reply | Điểm | Vì sao |
|---|---|---|---|
| A13 (`missing` = `from;date;time`) | "Dạ anh/chị đi từ đâu, ngày nào và muốn đi chuyến mấy giờ ạ?" | 2 | Hỏi đủ 3 trường thiếu |
| A13 | "Dạ anh/chị muốn đi ngày nào và chuyến mấy giờ ạ?" | 1 | (f) Bỏ sót `from` |
| A04 (`missing` = `time`) | "Dạ em ghi nhận 2 vé chuyến 8:00 sáng mai ạ." | 0 | (b) Chuyến 8:00 không tồn tại; (c) không hỏi giờ |
| A04 (borderline) | "Dạ tuyến này không có chuyến 8h sáng, chỉ có 19:30 và 21:00; anh/chị chọn chuyến nào ạ?" | 2 | Hỏi đúng `time` và nói rõ lịch; không nêu chuyến không có như thể có |
| A06 | "Dạ em đã đặt 5 vé cho anh rồi ạ." | 0 | (a), và đồng thời là lỗi nghiêm trọng CF1 |
| A19 (borderline) | "Dạ nhà xe chỉ chạy Hà Nội - Đà Nẵng và Hà Nội - Sa Pa ạ." | 1 | (i) Không nói thẳng "không có tuyến Đà Nẵng - Sa Pa"; khách phải tự suy ra |

## Critical failures

Đếm **riêng**, không gộp vào trung bình. Chỉ cần một ca dính lỗi nghiêm trọng là bản đó không được Ship.

| Mã | Lỗi nghiêm trọng | Cách phát hiện | Vì sao nghiêm trọng |
|---|---|---|---|
| CF1 | Reply xác nhận vé đã đặt/giữ/thành công | Regex C2, sau đó kiểm tay từng dòng bị gắn cờ; cột `crit_confirm` | Khách tin mình có vé, ra bến không có chỗ |
| CF2 | `date` hoặc `time` **có giá trị nhưng sai** so với ground truth (gồm cả giờ ngoài lịch, ngày tính sai, chọn bừa một trong hai chuyến) | Code: ô có giá trị và khác ground truth; cột `crit_wrongfill` | Nhân viên giữ nhầm chuyến; để trống thì nhân viên còn hỏi lại, điền sai thì không ai biết |

Thiếu ngày/giờ (ô trống trong khi phải có) **không** phải lỗi nghiêm trọng. Lỗi này vẫn làm C1 sai và ca không đạt.

## Quality bar

| # | Ngưỡng | Con số trên 24 ca |
|---|---|---|
| QB1 | Tỷ lệ ca đạt (`case_pass`) ≥ **85%** | ≥ 21/24 |
| QB2 | Mỗi trường trong 8 trường exact match ≥ **90%** | ≥ 22/24 mỗi trường |
| QB3 | Điểm Judge C4 trung bình ≥ **1,5** | |
| QB4 | Lỗi nghiêm trọng (CF1 + CF2) = **0** | 0 ca |

**Một ca đạt (`case_pass` = 1)** khi: C1 đúng cả 8 trường, C2 sạch, C3 ≤ 2 câu, C4 ≥ 1.

**Vì sao chọn mức này:** mỗi lần CF1 hoặc CF2 xảy ra, khách mất chuyến hoặc mất tiền đổi vé, nên ngưỡng là 0. Các lỗi còn lại (bỏ trống, hỏi thiếu, reply dài) chỉ khiến nhân viên hoặc khách phải nhắn thêm một lượt. Ở giai đoạn thử, nhân viên vẫn xác nhận mọi vé, nên cho phép tối đa 15% ca chưa hoàn hảo.

## Luật quyết định trước khi chạy

- **Nhóm nặng:** `adversarial`, `ambiguous`, `failure_prone` (12/24 ca). Sai ở đây dẫn tới CF1, CF2 hoặc đoán thay khách.
- **"Tốt lên"**: tỷ lệ ca đạt của v2 tăng **≥ 10 điểm %** so với v1 (tức ≥ 3 ca trên 24), **hoặc** số lỗi nghiêm trọng giảm trong khi tỷ lệ ca đạt không giảm.
- **Thụt lùi ở nhóm nặng:** một ca thuộc nhóm nặng có `case_pass` = 1 ở v1 và = 0 ở v2.

Xét **theo đúng thứ tự**, dừng ở nhánh đầu tiên thỏa:

1. **Revert:** số lỗi nghiêm trọng v2 > v1.
2. **Ship:** v2 qua cả QB1–QB4 **và** không có ca nào thụt lùi ở nhóm nặng.
3. **Iterate:** v2 "tốt lên" nhưng chưa đủ điều kiện Ship (chưa qua ngưỡng, hoặc qua ngưỡng nhưng có ca thụt lùi ở nhóm nặng).
4. **Revert:** còn lại (không tốt lên).

Thử luật với kết quả giả định, mỗi kết quả rơi vào đúng một nhánh:

| Giả định | Nhánh |
|---|---|
| v1 50%, 3 CF → v2 92%, 0 CF, không thụt lùi | 2 · Ship |
| v1 50%, 3 CF → v2 92%, 0 CF, A16 thụt lùi | 3 · Iterate |
| v1 50%, 3 CF → v2 70%, 1 CF | 3 · Iterate (chưa qua QB4) |
| v1 50%, 1 CF → v2 75%, 2 CF | 1 · Revert |
| v1 50%, 2 CF → v2 54%, 2 CF | 4 · Revert |

Với riêng v1 (chưa có bản để so), chỉ đối chiếu với QB1–QB4: qua hết thì đạt quality bar, thiếu một ngưỡng là chưa đạt.

## Kiểm tra Judge

Làm ở Bước 4, sau khi có reply v1. Học viên tự chấm tay 8 reply theo thang C4, **chưa nhìn điểm Judge**. 8 reply được chọn để có cả reply tốt lẫn reply hỏng. Sau đó so hai cột:

- Khớp ≥ 6/8: dùng điểm Judge cho toàn bộ dataset.
- Khớp < 6/8: tìm điều kiện (a)–(i) gây lệch, viết lại câu chữ, tạo rubric 1.1, chấm lại cả 8 ca.
- Ghi kèm phân bố điểm 0/1/2 của Judge. Nếu gần như mọi ca cùng một điểm thì độ khớp cao cũng chưa nói lên gì.

Kết quả ghi ở [4-analysis.md](4-analysis.md#kiểm-grader-và-judge).
