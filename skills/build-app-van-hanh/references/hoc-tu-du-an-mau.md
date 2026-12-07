# Học và lớn lên như một kỹ sư AI từ các dự án mẫu

Đọc file này khi cần dựng một năng lực AI chưa từng làm: RAG, agent nhiều bước, MCP, voice, đánh giá chất lượng. Mục đích là học nhanh từ dự án mẫu có sẵn thay vì tự mò, mà không rước rủi ro.

## Mục lục
1. Kho dự án mẫu AI Engineering Hub
2. Bản đồ: bài toán của Sao khớp dự án mẫu nào
3. Cách học từ một dự án mẫu
4. Từ dự án mẫu tới bản dùng thật
5. Lộ trình năng lực kỹ sư AI
6. Sổ tay học

## 1. Kho dự án mẫu AI Engineering Hub

Repo `patchy631/ai-engineering-hub`, ghi nhận ngày 15/11/2026:

- Tự mô tả là bộ hướng dẫn chuyên sâu về LLM, RAG và ứng dụng agent thực tế, với hơn 93 dự án ở mọi cấp độ.
- Giấy phép MIT. Khoảng 41,8 nghìn sao trên GitHub.
- Chia ba cấp: 22 dự án cơ bản, 48 trung cấp, 23 nâng cao.
- Các nhóm chủ đề: OCR và thị giác, giao diện chat, RAG cơ bản và nâng cao, đa phương thức, agent và workflow, giọng nói và âm thanh, MCP, so sánh và đánh giá mô hình, tinh chỉnh mô hình, hệ nhiều agent, hệ thống cho production. Có kèm một lộ trình học AI Engineering.
- Mỗi dự án nằm trong một thư mục riêng, có hướng dẫn riêng.

Lưu ý khi dùng:

- Đã quét tĩnh toàn repo ngày 15/11/2026 tại commit 042aeb5, kết luận Vàng. Máy quét gặp 40 chỗ tải về rồi chạy thẳng: đó là lệnh cài Ollama và uv trong README của các dự án con, không phải mã tự chạy. Không dán nguyên các lệnh đó, cài công cụ theo đường chính thức. Repo có hơn 90 dự án con với thư viện phụ thuộc riêng, nên vẫn kiểm riêng dự án con sắp chạy.
- Nhiều dự án dùng dịch vụ bên thứ ba cần tài khoản và khóa API. Đọc phần yêu cầu trước, dùng khóa thử, không dùng khóa của hệ thống thật.
- Phần lớn dự án viết bằng Python và dùng nhiều mô hình khác nhau. Stack của Sao là TypeScript trên Cloudflare và agent trên Claude. Dự án mẫu là để học mẫu thiết kế, không phải để sao chép nguyên.
- Chữ production-ready là lời tự mô tả của repo. Coi mọi dự án mẫu là bản thử cho tới khi đã qua quy trình build của mình.

Sao đã xác nhận đây là repo cần học theo.

## 2. Bản đồ: bài toán của Sao khớp dự án mẫu nào

| Bài toán trong hệ thống của Sao | Nhóm dự án mẫu nên xem | Học cái gì |
|---|---|---|
| Trợ lý nội bộ trả lời từ tài liệu và dữ liệu công ty | RAG cơ bản, RAG nâng cao | Cắt tài liệu, tìm kiếm, trích nguồn, khi nào RAG sai |
| Agent lễ tân hiểu tin nhắn khách, tách thông tin | Agent và workflow | Đầu ra có cấu trúc, dùng công cụ, xử lý khi không chắc |
| Đọc hóa đơn, phiếu, ảnh chụp chứng từ | OCR và thị giác, đa phương thức | Tách trường từ ảnh, kiểm lại kết quả |
| Nối agent với n8n, Lark, hub dữ liệu | MCP | Thiết kế công cụ cho agent, phân quyền |
| Ghi chú giọng nói, trợ lý nói chuyện | Giọng nói và âm thanh | Chuỗi nghe, hiểu, nói. Xem thêm `voice.md` |
| Phân tích số và viết nhận xét cho bản tin | Agent và workflow, hệ nhiều agent | Chia vai agent, kiểm chéo |
| Biết agent có làm tốt không | So sánh và đánh giá mô hình | Bộ ví dụ kiểm, chấm điểm, quan sát khi chạy |
| Nghiên cứu sâu một chủ đề hay một khách hàng | Hệ nhiều agent nghiên cứu | Lập kế hoạch, tìm, tổng hợp, trích nguồn |
| Xử lý tài liệu khối lượng lớn | Hệ thống cho production | Hàng đợi, thử lại, theo dõi |

Tên từng dự án trong repo đổi theo thời gian. Mở README của repo để chọn dự án cụ thể trong nhóm.

## 3. Cách học từ một dự án mẫu

Mỗi lần học giới hạn trong 60 tới 90 phút, theo sáu bước:

1. **Đặt câu hỏi.** Viết ra một câu hỏi cụ thể cần trả lời, ví dụ làm sao để agent trả lời kèm nguồn trích. Không học lan man.
2. **Đọc trước khi chạy.** Đọc README và điểm vào của chương trình. Vẽ lại luồng dữ liệu trong năm dòng: vào từ đâu, qua những bước nào, ra cái gì.
3. **Kiểm an toàn.** Chạy `kiem-tra-repo` cho dự án con đó.
4. **Chạy trong môi trường tách biệt.** Khóa thử, dữ liệu giả, không nối hệ thống thật.
5. **Phá nó.** Đưa dữ liệu tiếng Việt, dữ liệu bẩn, câu hỏi ngoài phạm vi. Ghi lại nó hỏng ở đâu. Đây là phần học được nhiều nhất.
6. **Rút mẫu thiết kế.** Viết lại bằng lời của mình: mẫu này giải bài toán gì, cần gì, giới hạn ở đâu, áp vào hệ của mình thế nào.

Không sao chép code vào dự án thật ở bước này. Thứ mang về là mẫu thiết kế và bài học.

## 4. Từ dự án mẫu tới bản dùng thật

Dự án mẫu thường thiếu những thứ sau. Bổ sung đủ trước khi coi là dùng thật:

| Thiếu | Bổ sung |
|---|---|
| Đánh giá chất lượng | Bộ 20 tới 50 ví dụ thật có đáp án, chạy lại mỗi lần đổi prompt hay mô hình |
| Xử lý lỗi | Thử lại có giới hạn, đường lùi sang người, báo khi lỗi |
| Bảo vệ khỏi lệnh cài trong dữ liệu | Tách chỉ dẫn và dữ liệu, không làm theo lệnh nằm trong nội dung bên ngoài gửi vào |
| Phân quyền | Agent chỉ thấy dữ liệu trong quyền của người gọi |
| Log và đo | Ghi đầu vào, đầu ra, phiên bản prompt, thời gian, chi phí, có bị người sửa không |
| Kiểm soát chi phí | Lọc trước bằng luật, chọn mô hình vừa đủ, trần chi phí ngày |
| Tiếng Việt | Thử với dữ liệu tiếng Việt thật, có dấu và không dấu, có từ tiếng Anh chen vào |
| Dữ liệu cá nhân | Biết dữ liệu gửi đi đâu, có được phép không |
| Khớp stack | Viết lại theo stack của dự án và hợp đồng agent trong `he-agent.md` |

Cách chuyển: viết hợp đồng agent theo mẫu trong `he-agent.md`, dựng lại phần lõi trên stack của mình, chạy ở bậc soạn sẵn có người duyệt, đo vài tuần rồi mới nâng bậc.

## 5. Lộ trình năng lực kỹ sư AI

Học theo thứ tự này, mỗi bậc gắn với một việc thật trong dự án của Sao để có chỗ áp dụng ngay:

| Bậc | Năng lực | Việc thật để tập |
|---|---|---|
| 1 | Gọi mô hình, viết prompt rõ, lấy đầu ra có cấu trúc | Agent tách thông tin từ tin nhắn khách |
| 2 | Cho mô hình đọc tài liệu của mình và trích nguồn | Trợ lý nội bộ trả lời theo tài liệu sản phẩm |
| 3 | Cho mô hình dùng công cụ | Agent tra đơn hàng, tra khách trong hub |
| 4 | Đánh giá: bộ ví dụ kiểm, đo, so sánh phiên bản | Bảng chất lượng hằng tuần cho từng agent |
| 5 | Agent nhiều bước và nhiều agent | Chuỗi nghiên cứu khách hàng trước cuộc gặp |
| 6 | Vận hành: log, chi phí, lỗi, an toàn | Giám sát và trần chi phí cho hệ agent |
| 7 | Giọng nói, hình ảnh | Ghi chú giọng nói sau cuộc gặp, đọc chứng từ |
| 8 | Tinh chỉnh mô hình | Chỉ khi các bậc trên đã hết dư địa, hiếm khi cần |

Bậc 4 thường bị bỏ qua và là bậc phân biệt người làm thử với người làm thật. Không có đánh giá thì không biết thay đổi của mình làm hệ thống tốt lên hay tệ đi.

## 6. Sổ tay học

Mỗi lần học xong một dự án mẫu, ghi một mục vào `docs/LEARNINGS.md` của dự án đang làm, hoặc vào sổ tay chung của Sao:

```
Ngày: <ngày>
Dự án mẫu: <tên>, commit <mã>
Câu hỏi cần trả lời: ...
Luồng dữ liệu trong năm dòng: ...
Mẫu thiết kế rút ra: ...
Nó hỏng ở đâu khi thử: ...
Áp vào hệ của mình: <việc cụ thể, hoặc chưa áp vì lý do gì>
```

Khi một mẫu thiết kế đã được áp thành công hai lần, đưa nó vào skill tương ứng để lần sau không phải học lại.
