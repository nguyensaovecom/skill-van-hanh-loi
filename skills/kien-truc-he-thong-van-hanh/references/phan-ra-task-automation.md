# Phân rã task và thang ưu tiên automation

Đọc file này ở bước 4. Mục đích: biến luồng vận hành thành danh sách task có điểm số, để quyết định cái gì tự động hóa trước, cái gì giữ cho con người.

## Mục lục
1. Cách phân rã
2. Thang chấm điểm
3. Ma trận quan trọng và lặp lại
4. Năm bậc automation
5. Con người ở khâu quan trọng
6. Thứ tự triển khai
7. Ví dụ chấm điểm

## 1. Cách phân rã

Đi theo ba tầng:

- **Luồng.** Một chuỗi tạo ra kết quả kinh doanh, ví dụ từ lead tới tiền về.
- **Bước.** Một đoạn có đầu ra rõ và có người chịu trách nhiệm, ví dụ gửi báo giá.
- **Task.** Một hành động đơn không chia nhỏ hơn được mà vẫn có nghĩa, ví dụ lấy bảng giá, tính chiết khấu, tạo file, gửi cho khách, ghi nhận đã gửi.

Một task được phân rã đủ khi trả lời được: đầu vào là gì, lấy từ đâu, ai làm, theo luật nào, đầu ra là gì, đi đâu tiếp, sai thì hậu quả gì.

Ghi mỗi task theo mẫu:

| Mã | Task | Thuộc bước | Người làm | Đầu vào | Luật xử lý | Đầu ra | Tần suất | Thời gian mỗi lần |
|---|---|---|---|---|---|---|---|---|

Chú ý các task ẩn mà người làm không coi là việc: hỏi lại đồng nghiệp, tìm file, copy từ chỗ này sang chỗ kia, nhắc người khác, kiểm tra lại. Các task ẩn này thường chiếm nhiều thời gian nhất và dễ tự động hóa nhất.

## 2. Thang chấm điểm

Chấm mỗi task theo 6 tiêu chí, mỗi tiêu chí từ 1 tới 5.

| Tiêu chí | 1 điểm | 3 điểm | 5 điểm |
|---|---|---|---|
| Quan trọng: tác động tới doanh thu, tiền, khách hàng, rủi ro | Hầu như không ảnh hưởng | Ảnh hưởng gián tiếp | Sai là mất tiền hoặc mất khách |
| Lặp lại: tần suất và khối lượng | Vài lần một quý | Hằng tuần | Nhiều lần mỗi ngày |
| Rõ luật: mức độ xử lý theo quy tắc | Cần phán đoán sâu, mỗi lần một khác | Có luật nhưng nhiều ngoại lệ | Luật rõ, ít ngoại lệ |
| Sẵn dữ liệu: đầu vào đã ở dạng số chưa | Nằm trong đầu người hoặc trên giấy | Có nhưng rải rác, cần làm sạch | Có sẵn, có cấu trúc, lấy được qua API |
| Chi phí lỗi khi làm tay | Hiếm khi sai, sai cũng nhẹ | Thỉnh thoảng sai, sửa được | Hay sai, sai là đắt |
| Dễ xây: độ khó và độ phụ thuộc bên ngoài | Phụ thuộc bên thứ ba khó kiểm soát | Xây được, cần vài tuần | Xây nhanh, ít phụ thuộc |

Điểm ưu tiên = Quan trọng × Lặp lại + Rõ luật + Sẵn dữ liệu + Chi phí lỗi + Dễ xây. Tối đa 45.

Cách đọc:

- 30 trở lên: tự động hóa ngay trong giai đoạn đầu.
- 20 tới 29: tự động hóa ở giai đoạn sau, hoặc bán tự động trước.
- Dưới 20: để người làm, chỉ ghi log.

Hai luật gác cổng đặt trên điểm số:

- Rõ luật dưới 3 thì không tự động hoàn toàn dù điểm cao. Dùng bậc đề xuất hoặc bậc có người duyệt.
- Sẵn dữ liệu dưới 3 thì việc đầu tiên là làm cho dữ liệu có, không phải viết automation.

Điểm số là công cụ để bàn, không phải để phán. Luôn giải thích bằng lời vì sao một task được xếp ở đâu, và sẵn sàng đổi khi khách có lý do vận hành hợp lý.

## 3. Ma trận quan trọng và lặp lại

Dùng để trình bày nhanh cho người ra quyết định.

| | Lặp lại nhiều | Lặp lại ít |
|---|---|---|
| **Quan trọng cao** | Đưa lên automation trước tiên. Đây là xương sống của hệ thống. | Giữ con người quyết, hệ thống chuẩn bị sẵn dữ liệu và ngữ cảnh. |
| **Quan trọng thấp** | Tự động hóa khi rẻ, hoặc gộp, hoặc bỏ hẳn. | Bỏ qua, không đưa vào hệ thống. |

Trước khi tự động hóa một task, luôn hỏi theo thứ tự: bỏ được không, gộp được không, đơn giản hóa được không, rồi mới tự động hóa. Tự động hóa một việc không cần làm là lãng phí khó thấy nhất.

## 4. Năm bậc automation

| Bậc | Tên | Hệ thống làm gì | Con người làm gì | Dùng khi |
|---|---|---|---|---|
| 0 | Ghi nhận | Chỉ lưu log | Làm toàn bộ | Việc hiếm, cần phán đoán |
| 1 | Nhắc và dẫn | Nhắc đúng lúc, đưa sẵn thông tin, checklist | Thực hiện | Việc cần người nhưng hay quên, hay thiếu bước |
| 2 | Soạn sẵn | Chuẩn bị đầy đủ kết quả nháp | Xem, sửa, bấm xác nhận | Việc có luật nhưng nhiều ngoại lệ, hoặc hậu quả lớn |
| 3 | Tự chạy, báo ngoại lệ | Tự làm trong ngưỡng, ngoài ngưỡng thì hỏi | Xử lý ngoại lệ, xem báo cáo | Việc rõ luật, khối lượng lớn |
| 4 | Tự chạy hoàn toàn | Làm hết, tự đối soát | Giám sát chỉ số, chỉnh luật | Việc rất rõ luật, sai thì hệ thống tự phát hiện |

Nguyên tắc leo bậc: bắt đầu thấp hơn một bậc so với mức có thể. Chạy ở bậc 2 vài tuần để đo tỷ lệ người phải sửa. Khi tỷ lệ sửa thấp và ổn định thì nâng lên bậc 3. Làm vậy vừa an toàn vừa tạo niềm tin cho người dùng.

Với các bước dùng AI để hiểu ngôn ngữ hoặc phân loại, mặc định ở bậc 2 cho mọi hành động có hậu quả về tiền, khách hàng hoặc dữ liệu gốc. AI có thể sai một cách tự tin, nên cần người xác nhận cho tới khi có số đo độ chính xác.

## 5. Con người ở khâu quan trọng

Automation không thay con người ở các khâu sau. Hệ thống phải thiết kế điểm dừng rõ ràng:

- **Tiền đi ra.** Chi, hoàn tiền, chiết khấu vượt ngưỡng, công nợ vượt hạn mức.
- **Cam kết với khách lớn.** Báo giá đặc biệt, điều khoản hợp đồng, thời hạn giao hàng ngoài chuẩn.
- **Nhân sự.** Đánh giá, thưởng phạt, phân công lại.
- **Ngoại lệ.** Mọi thứ nằm ngoài luật đã định.
- **Thay đổi luật.** Sửa giá, sửa ngưỡng, sửa quy trình.
- **Giao tiếp nhạy cảm.** Khiếu nại, xin lỗi, từ chối.

Thiết kế một điểm duyệt tốt:

1. Người duyệt nhận đủ ngữ cảnh trong một thẻ: việc gì, của ai, con số liên quan, lịch sử, đề xuất của hệ thống.
2. Quyết định bằng một thao tác, ngay trong chat.
3. Có hạn duyệt. Quá hạn thì nhắc, quá nữa thì chuyển người thay thế đã định trước.
4. Sau khi duyệt, hệ thống tự thực thi phần còn lại và báo kết quả.
5. Mọi quyết định được ghi log kèm lý do nếu khác đề xuất.

Mục tiêu là quản lý nhàn mà vẫn nắm quyền: họ nhìn dữ liệu, nhìn log, và chỉ ra các quyết định thật sự cần họ.

## 6. Thứ tự triển khai

Sau khi chấm điểm, xếp task vào các đợt:

- **Đợt 1, nền móng.** Thực thể lõi, log sự kiện, một luồng tạo tiền chạy từ đầu tới cuối ở bậc 1 và 2. Mục tiêu là có dữ liệu sạch và giá trị đầu tiên trong 2 tới 4 tuần.
- **Đợt 2, tăng tốc.** Nâng các task điểm cao lên bậc 3, thêm báo cáo đẩy tự động theo vai.
- **Đợt 3, mở rộng.** Đấu nối thêm kênh và hệ thống, thêm luồng thứ hai, thêm tầng phân tích.
- **Đợt 4, tối ưu.** Dự báo, gợi ý, tự điều chỉnh luật dựa trên dữ liệu đã tích lũy.

Mỗi đợt phải tự đứng được: dừng ở cuối đợt nào thì doanh nghiệp vẫn dùng được và có lợi.

## 7. Ví dụ chấm điểm

Luồng bán B2B của một công ty dịch vụ, bước gửi báo giá và follow:

| Task | Quan trọng | Lặp lại | Rõ luật | Sẵn dữ liệu | Chi phí lỗi | Dễ xây | Điểm | Bậc đề xuất |
|---|---|---|---|---|---|---|---|---|
| Ghi nhận lead mới từ form và Zalo OA | 5 | 5 | 5 | 4 | 4 | 4 | 42 | 4 |
| Gán người sở hữu lead | 5 | 5 | 4 | 4 | 4 | 5 | 42 | 3 |
| Nhắc follow khi quá hạn | 5 | 5 | 5 | 4 | 5 | 5 | 44 | 4 |
| Soạn báo giá theo gói chuẩn | 4 | 4 | 4 | 3 | 4 | 3 | 30 | 2 |
| Duyệt chiết khấu trên ngưỡng | 5 | 2 | 2 | 4 | 5 | 4 | 25 | 2, luôn có người duyệt |
| Đàm phán điều khoản với khách lớn | 5 | 1 | 1 | 2 | 5 | 1 | 14 | 0, chỉ ghi log |
| Tổng hợp báo cáo pipeline cuối ngày | 3 | 5 | 5 | 4 | 3 | 5 | 32 | 4 |

Đọc bảng: ba task đầu và task báo cáo tạo thành đợt 1. Soạn báo giá vào đợt 2 sau khi chuẩn hóa bảng giá. Duyệt chiết khấu có điểm trung bình nhưng thuộc khâu tiền nên được làm sớm ở dạng thẻ duyệt. Đàm phán giữ cho con người.
