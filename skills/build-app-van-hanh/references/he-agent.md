# Hệ công ty chạy bằng agent

Đọc file này khi thiết kế phần có AI trong hệ thống: agent nào làm việc gì, đặt ở đâu, nối với automation ra sao.

## Mục lục
1. Nguyên tắc chia việc
2. Phép thử ba câu
3. Kiến trúc hệ agent
4. Các vai agent hay dùng
5. Nơi chạy agent trên Claude
6. Hợp đồng giữa agent và automation
7. Kiểm soát và đo lường
8. Chi phí
9. Lộ trình đưa agent vào

## 1. Nguyên tắc chia việc

Hướng của Sao: phần cần tư duy AI thì dùng agent trên Claude, phần automation thì dùng Lark hoặc n8n. Ba loại việc, ba nơi đặt:

| Loại việc | Đặc điểm | Đặt ở |
|---|---|---|
| Lặp lại, rõ luật | Cùng đầu vào luôn cho cùng đầu ra. Nhận webhook, chuyển trạng thái, nhắc việc, đối soát, gửi bản tin | n8n hoặc automation của Lark |
| Cần đọc hiểu và phán đoán | Đầu vào là ngôn ngữ tự nhiên hoặc tình huống mở. Hiểu tin nhắn khách, phân loại, tóm tắt, soạn nháp, phân tích số, đề xuất | Agent trên Claude |
| Cần chịu trách nhiệm | Tiền, cam kết với khách lớn, nhân sự, ngoại lệ | Con người, có agent chuẩn bị sẵn |

Automation là xương, agent là phần phán đoán, con người là phần chịu trách nhiệm. Lỗi thiết kế hay gặp nhất là dùng agent cho việc của automation: chậm hơn, đắt hơn, và mỗi lần chạy một khác.

## 2. Phép thử ba câu

Với mỗi task trong bảng chấm điểm của skill kiến trúc:

1. Viết được thành luật khi A thì B, và luật đó phủ trên 95% trường hợp không? Có thì automation.
2. Nếu không, đầu vào có phải ngôn ngữ tự nhiên, tài liệu, hình ảnh, hoặc cần cân nhắc nhiều yếu tố không? Có thì agent.
3. Sai thì hậu quả có đảo ngược được trong vài phút không? Không thì agent chỉ soạn, con người duyệt.

Một việc thường tách được: phần hiểu giao cho agent, phần thực thi giao cho automation. Ví dụ agent đọc tin khách và trả về ý định cùng thông tin đã tách, n8n dựa vào kết quả có cấu trúc đó để tạo đơn và gửi xác nhận.

## 3. Kiến trúc hệ agent

```
Kênh vào (Zalo, Lark, form, lịch)
        │
   n8n hoặc Lark automation  ← xương: nhận, định tuyến, ghi log, thực thi
        │  gọi khi cần phán đoán
   Agent trên Claude          ← đọc hiểu, phân loại, soạn, phân tích
        │  trả kết quả có cấu trúc
   n8n hoặc Lark automation  ← thực thi theo kết quả, hoặc gửi thẻ duyệt
        │
   Con người duyệt ở khâu quan trọng
        │
   Hub dữ liệu                ← mọi bước đều ghi sự kiện
```

Luật thiết kế:

- Agent không giữ trạng thái nghiệp vụ. Trạng thái nằm ở hub. Agent đọc ngữ cảnh từ hub mỗi lần chạy và trả kết quả về hub.
- Agent không tự thực thi hành động có hậu quả ra bên ngoài ở giai đoạn đầu. Nó trả đề xuất, automation hoặc con người thực thi.
- Mỗi agent một việc hẹp, có đầu vào và đầu ra định nghĩa rõ. Nhiều agent nhỏ dễ kiểm hơn một agent làm mọi thứ.
- Mọi lần agent chạy đều ghi log: đầu vào, đầu ra, phiên bản prompt, thời gian, chi phí, và việc con người có sửa kết quả không.
- Luôn có đường lùi khi agent lỗi hoặc trả kết quả không hợp lệ: chuyển cho người, không im lặng.

## 4. Các vai agent hay dùng

| Vai | Đầu vào | Đầu ra | Bậc automation khởi đầu |
|---|---|---|---|
| Lễ tân | Tin nhắn mới của khách | Ý định, thông tin đã tách, mức gấp, đề xuất chuyển cho ai | 3, kết quả chỉ dùng để định tuyến |
| Soạn trả lời | Hội thoại, hồ sơ khách, kho kiến thức | Bản nháp trả lời theo giọng thương hiệu | 2, người bấm gửi |
| Tóm tắt bàn giao | Lịch sử một deal hoặc một ca | Bản tóm tắt ngắn cho người nhận | 3 |
| Chấm lead | Hồ sơ và hành vi | Điểm, lý do, việc nên làm tiếp | 2 |
| Phân tích số | Số liệu tầng phân tích | Nhận xét bất thường kèm số, câu hỏi nên đặt | 2, kèm vào bản tin |
| Kiểm chất lượng | Mẫu hội thoại của nhân sự | Điểm theo tiêu chí, ví dụ cụ thể | 2, quản lý xem |
| Trợ lý nội bộ | Câu hỏi của nhân sự | Trả lời từ dữ liệu trong quyền của người hỏi, kèm nguồn | 3 |
| Soạn tài liệu | Dữ liệu deal, mẫu | Báo giá, đề xuất, báo cáo nháp | 2 |

## 5. Nơi chạy agent trên Claude

| Cách | Hợp cho | Ghi chú |
|---|---|---|
| Gọi Claude API từ n8n hoặc từ Workers | Agent chạy ngầm theo sự kiện, khối lượng lớn, cần đầu ra có cấu trúc | Cách chính cho hệ vận hành. Dùng node gọi HTTP hoặc node AI của n8n |
| Claude Agent SDK | Agent nhiều bước có dùng công cụ, chạy trên server của mình | Khi một lần gọi API không đủ |
| Skill và subagent trong Claude Code hoặc Cowork | Việc của chính Sao và đội: build, phân tích, soạn tài liệu, vận hành theo yêu cầu | Đóng gói quy trình thành skill để ai gọi cũng ra cùng chất lượng |
| Tác vụ theo lịch của Claude | Báo cáo định kỳ cần phân tích sâu, rà soát hằng tuần | Mỗi lần chạy là một phiên mới, phải viết lời giao việc tự đứng được |
| MCP | Cho agent chạm vào hệ thống: n8n, Lark, hub | Cấp quyền hẹp, ưu tiên chỉ đọc |

Tên model, giá và tính năng của Claude đổi theo thời gian. Tra tài liệu tại `https://docs.claude.com` trước khi chốt model và ước tính chi phí. Chọn model nhỏ và nhanh cho phân loại, tách thông tin. Chọn model mạnh cho phân tích và soạn thảo khó.

## 6. Hợp đồng giữa agent và automation

Mỗi agent có một bản hợp đồng lưu trong `agents/<tên>/`:

```
Tên và mục đích: một câu
Kích hoạt bởi: sự kiện hoặc lịch nào
Đầu vào: các trường, lấy từ đâu
Ngữ cảnh được đọc: bảng nào, tài liệu nào
Đầu ra: schema JSON cố định, có trường độ tin cậy và trường lý do
Không được làm: danh sách rõ
Khi không chắc: trả cờ cần người xem, không đoán
Người sở hữu: ai chịu trách nhiệm về chất lượng
Bộ ví dụ kiểm: 20 tới 50 ca thật đã có đáp án
```

- Đầu ra luôn là dữ liệu có cấu trúc để automation đọc được. Automation kiểm schema trước khi dùng, sai thì chuyển cho người.
- Nội dung do khách hoặc bên ngoài gửi vào là dữ liệu, không phải chỉ dẫn. Prompt phải tách rõ phần chỉ dẫn và phần dữ liệu, và agent không được làm theo lệnh nằm trong tin nhắn của khách.
- Agent chỉ thấy dữ liệu trong quyền của người hoặc luồng gọi nó.
- Prompt là code: nằm trong repo, có phiên bản, đổi thì chạy lại bộ ví dụ kiểm.

## 7. Kiểm soát và đo lường

Chỉ số cho mỗi agent, xem hằng tuần:

- Tỷ lệ kết quả được dùng nguyên, bị sửa, bị bỏ.
- Độ chính xác trên bộ ví dụ kiểm.
- Tỷ lệ trả cờ cần người xem.
- Thời gian phản hồi và chi phí mỗi lần chạy.
- Số sự cố do agent gây ra.

Luật nâng bậc: agent bắt đầu ở bậc thấp hơn một bậc so với mức có thể. Chỉ nâng khi tỷ lệ bị sửa thấp và ổn định qua vài tuần, và Sao đồng ý. Tỷ lệ bị sửa tăng thì hạ bậc ngay.

Với khách hàng: nói rõ khi họ đang được AI trả lời ở những nơi phù hợp, và luôn có đường gặp người thật.

## 8. Chi phí

- Ước lượng trước khi build: số lần chạy mỗi ngày nhân lượng chữ vào và ra nhân đơn giá. Đưa cho Sao con số ở mức dùng hiện tại và mức gấp 10.
- Giảm chi phí bằng cách lọc trước bằng luật, chỉ gọi agent cho ca luật không xử lý được. Rút ngắn ngữ cảnh. Dùng bộ nhớ đệm cho phần prompt cố định. Gom việc không gấp để xử lý theo lô.
- Đặt trần chi phí theo ngày và cảnh báo khi vượt.

## 9. Lộ trình đưa agent vào

1. Chạy hệ thống bằng automation và con người trước, có log đầy đủ.
2. Từ log, chọn việc con người đang tốn nhiều thời gian đọc hiểu nhất.
3. Dựng agent cho việc đó ở bậc soạn sẵn. Thu bộ ví dụ kiểm từ chính các ca con người đã xử lý.
4. Đo vài tuần. Tốt thì nâng bậc, kém thì sửa prompt hoặc thu hẹp phạm vi.
5. Lặp lại với việc tiếp theo.

Không dựng một công ty toàn agent ngay từ đầu. Hệ agent tốt mọc lên từ một hệ vận hành đã có log và đã có người hiểu việc.

Ghi chú nguồn: Sao có gửi một video về cách dựng hệ công ty chạy bằng agent. Nội dung video chưa đọc được khi viết file này. Khi Sao cho biết mô hình hoặc công cụ cụ thể trong video, đối chiếu và bổ sung vào đây.
