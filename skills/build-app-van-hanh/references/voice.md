# Năng lực giọng nói cho app

Đọc file này khi app cần nghe hoặc nói. Thị trường công cụ giọng nói đổi rất nhanh và chất lượng tiếng Việt khác nhau nhiều giữa các nhà cung cấp. Các con số và tên sản phẩm ghi nhận ngày 15/11/2026. Trước khi chọn, tra lại và thử trên chính giọng nói của người dùng thật.

## Mục lục
1. Khi nào nên dùng giọng nói
2. Bốn kiểu tính năng
3. Kiến trúc voice agent
4. Chọn công cụ
5. Tiếng Việt
6. Thiết kế hội thoại bằng giọng
7. Nối vào hub và CRM
8. Quyền riêng tư và pháp lý
9. Chi phí
10. Checklist nghiệm thu
11. VibeVoice

## 1. Khi nào nên dùng giọng nói

Hợp khi tay hoặc mắt người dùng đang bận: kho, giao hàng, lái xe, hiện trường. Khi nhập liệu dài trên điện thoại. Khi người dùng không quen gõ. Khi cần gọi điện tự động với khối lượng lớn.

Không hợp khi nơi dùng ồn hoặc cần riêng tư, khi nội dung là bảng và số liệu cần nhìn, khi sai một từ là hỏng việc như số tiền hay số tài khoản mà không có bước xác nhận bằng mắt.

Giọng nói là thêm một cách nhập và xuất, không thay giao diện chữ. Luôn giữ đường làm bằng chữ.

## 2. Bốn kiểu tính năng

Xếp theo độ khó tăng dần. Chọn kiểu thấp nhất giải được bài toán.

| Kiểu | Là gì | Ví dụ | Độ khó |
|---|---|---|---|
| Đọc chính tả | Nói thành chữ vào một ô | Sale đọc ghi chú sau cuộc gặp | Thấp |
| Đọc thành tiếng | Chữ thành giọng nói | Đọc bản tin sáng khi đang lái xe | Thấp |
| Lệnh giọng nói | Một câu nói thành một hành động có cấu trúc | Tạo lịch hẹn với anh Minh sáng thứ sáu | Vừa |
| Hội thoại thời gian thực | Nói qua lại liên tục với agent, có ngắt lời | Trợ lý nhận đơn qua điện thoại, tổng đài tự động | Cao |

Với app vận hành nội bộ, ba kiểu đầu giải được phần lớn nhu cầu và rẻ hơn nhiều. Chỉ làm hội thoại thời gian thực khi có lý do kinh doanh rõ.

Mẫu hay dùng nhất: người dùng bấm giữ để nói, hệ thống chuyển thành chữ, agent trên Claude tách thành dữ liệu có cấu trúc, hiện lại cho người dùng xem và bấm xác nhận, rồi mới ghi vào hệ thống.

## 3. Kiến trúc voice agent

Hội thoại thời gian thực gồm sáu lớp: đường truyền âm thanh qua WebRTC hoặc điện thoại, nhận dạng giọng nói, điều phối lượt nói, mô hình ngôn ngữ kèm công cụ, tổng hợp giọng nói, và giám sát chất lượng.

Hai cách ghép:

| | Nối chuỗi: nghe ra chữ, mô hình xử lý, chữ ra tiếng | Giọng sang giọng trực tiếp |
|---|---|---|
| Độ trễ | Cao hơn, thường từ 1 tới vài giây | Thấp, khoảng nửa giây |
| Kiểm soát | Có bản chữ ở từng bước, gỡ lỗi và kiểm tra được | Khó biết vì sao agent nói vậy |
| Chọn mô hình | Tự do chọn từng lớp, dùng được Claude cho phần suy nghĩ | Gắn với nhà cung cấp mô hình giọng |
| Hợp cho | Giao dịch, việc cần dấu vết | Chào hỏi, trò chuyện nhẹ |

Với hệ thống vận hành cần log và dùng agent trên Claude, mặc định là nối chuỗi.

Ngưỡng tham khảo: phản hồi dưới khoảng 1,5 giây là tốt, 1,5 tới 3 giây là chấp nhận được, trên 3 giây là kém. Phàn nàn nhiều nhất của người dùng là bị ngắt lời khi chưa nói xong, nên phần phát hiện hết lượt nói quan trọng không kém độ trễ.

## 4. Chọn công cụ

| Nhu cầu | Lựa chọn | Ghi chú |
|---|---|---|
| Đọc chính tả trong trình duyệt | Web Speech API của trình duyệt | Miễn phí, nhưng hỗ trợ và chất lượng tiếng Việt khác nhau giữa các trình duyệt, yếu trên iPhone. Dùng làm bước đầu, có dự phòng |
| Đọc chính tả chất lượng cao | Dịch vụ nhận dạng giọng nói qua API, gửi tệp ghi âm hoặc truyền trực tiếp | Deepgram, AssemblyAI, ElevenLabs, Soniox, OpenAI Whisper, Google, và các nhà cung cấp Việt Nam |
| Đọc thành tiếng | Dịch vụ tổng hợp giọng nói qua API | ElevenLabs, Cartesia, OpenAI, Google, và các nhà cung cấp Việt Nam |
| Hội thoại thời gian thực, tự dựng | Khung điều phối mã nguồn mở | LiveKit Agents dễ đưa vào chạy thật hơn, Pipecat cho nhiều quyền kiểm soát hơn |
| Hội thoại thời gian thực, dựng nhanh | Nền tảng quản lý sẵn | Vapi, Retell. Hợp khi cần chạy trong dưới một tháng hoặc đang thử nghiệm |
| Gọi điện thoại thật | Cổng điện thoại SIP nối vào khung điều phối | Tại Việt Nam cần đầu số và nhà mạng trong nước, xem mục 8 |
| Giọng nói trong trang Artifact của Claude | Khả năng đọc chính tả và đọc thành tiếng có sẵn của trang | Chỉ dùng trong Artifact, không dùng cho app riêng |

Quy tắc chọn: dùng nền tảng quản lý sẵn khi khối lượng nhỏ và cần nhanh. Tự dựng bằng khung mã nguồn mở khi khối lượng lớn, cần tích hợp riêng, hoặc cần kiểm soát dữ liệu. Mọi repo mã nguồn mở đi qua `kiem-tra-repo`.

## 5. Tiếng Việt

Đây là điểm quyết định, đừng tin bảng xếp hạng chung.

- Tiếng Việt có thanh điệu và ba vùng giọng chính. Thử nhận dạng với giọng Bắc, Trung, Nam và giọng địa phương của chính người dùng.
- Từ riêng của doanh nghiệp là chỗ sai nhiều nhất: tên sản phẩm, tên khách, mã hàng, từ tiếng Anh chen vào. Chọn dịch vụ cho phép nạp từ vựng riêng, và dùng agent sửa lại theo danh mục sản phẩm sau khi nhận dạng.
- Số, tiền, ngày, số điện thoại cần bước chuẩn hóa: ba trăm rưỡi, hai lăm, mùng năm.
- Giọng đọc phải tự nhiên với người Việt. Nghe thử bằng tai người bản xứ với chính nội dung của mình, gồm tên riêng và số tiền.
- Nhà cung cấp trong nước có lợi thế về giọng vùng miền và đầu số điện thoại: FPT.AI, Viettel AI, VNPT SmartVoice, Zalo AI. Nhà cung cấp quốc tế có hỗ trợ tiếng Việt: ElevenLabs, Deepgram, AssemblyAI, Soniox, Google, OpenAI. Chưa có số đo so sánh độc lập trong file này.

Cách thử trước khi chọn: thu 30 tới 50 câu thật của người dùng thật trong môi trường thật, có đáp án đúng. Chạy qua 2 tới 3 dịch vụ. So tỷ lệ sai từ, tỷ lệ sai ở tên riêng và con số, độ trễ, giá. Giữ bộ câu này làm bộ kiểm tra lâu dài.

## 6. Thiết kế hội thoại bằng giọng

- Câu ngắn. Người nghe không cuộn lại được.
- Một câu hỏi mỗi lượt.
- Xác nhận lại thông tin quan trọng bằng lời và, khi có màn hình, bằng chữ.
- Cho ngắt lời. Agent dừng nói ngay khi người dùng nói.
- Có câu cho lúc không nghe rõ, tối đa hai lần hỏi lại rồi chuyển sang cách khác.
- Luôn có lối ra: gặp người thật, hoặc chuyển sang gõ.
- Nói rõ đây là trợ lý tự động ngay từ đầu.
- Không đọc ra những thứ nên nhìn: danh sách dài, bảng số. Gửi qua tin nhắn.
- Bấm giữ để nói đáng tin hơn tự phát hiện giọng nói ở nơi ồn.
- Hiện chữ đang nhận dạng theo thời gian thực để người dùng biết máy đang nghe.

## 7. Nối vào hub và CRM

- Mỗi lượt nói là một sự kiện: ai nói, bản chữ, độ tin cậy, hành động sinh ra.
- Lưu bản chữ làm dữ liệu chính. Tệp ghi âm chỉ lưu khi có lý do và có thời hạn xóa.
- Hành động có hậu quả do giọng nói kích hoạt đi qua đúng cửa kiểm soát như hành động từ giao diện: phân quyền, xác nhận, điểm duyệt.
- Agent tách ý định trả về dữ liệu có cấu trúc kèm độ tin cậy. Độ tin cậy thấp thì hỏi lại, không đoán.
- Ghi chú bằng giọng của sale sau cuộc gặp là nguồn dữ liệu rất tốt cho CRM: agent tóm tắt, tách việc cần làm, cập nhật deal, sale xác nhận.
- Đo: tỷ lệ lệnh giọng nói thành công ngay lần đầu, tỷ lệ phải sửa, tỷ lệ chuyển sang gõ.

## 8. Quyền riêng tư và pháp lý

- Giọng nói là dữ liệu cá nhân, và có thể là dữ liệu sinh trắc. Thu có mục đích, có sự đồng ý, có thời hạn lưu.
- Ghi âm cuộc gọi phải thông báo cho người ở đầu dây bên kia.
- Gửi âm thanh tới dịch vụ ở nước ngoài là chuyển dữ liệu cá nhân ra nước ngoài, xét theo Luật Bảo vệ dữ liệu cá nhân như phần pháp lý của skill kiến trúc.
- Gọi điện tự động tới khách chịu quy định về cuộc gọi rác: cần sự đồng ý, khung giờ, đầu số định danh.
- Không nhân bản giọng của người thật khi chưa có sự cho phép bằng văn bản.
- Agent giọng nói không giả làm người thật.

Đây là điểm cần hỏi người làm luật trước khi triển khai gọi điện tự động.

## 9. Chi phí

Giọng nói tính tiền theo phút hoặc theo ký tự ở từng lớp, cộng dồn lại. Trước khi build: ước lượng số phút mỗi ngày, lấy giá hiện hành của từng lớp, tính ở mức dùng hiện tại và mức gấp 10. Hội thoại thời gian thực đắt hơn nhiều so với đọc chính tả. Đặt trần chi phí theo ngày.

## 10. Checklist nghiệm thu
11. VibeVoice

- Thử với giọng ba miền và ở nơi dùng thật, có tiếng ồn.
- Tên sản phẩm, tên khách, số tiền, số điện thoại nhận đúng hoặc được hỏi lại.
- Mọi hành động có hậu quả đều có bước xác nhận.
- Ngắt lời được, không bị cắt lời khi đang nói.
- Độ trễ trong ngưỡng đã chọn.
- Có đường làm bằng chữ cho mọi việc.
- Người dùng biết khi nào máy đang nghe, và tắt được.
- Bản chữ được ghi log, tệp ghi âm theo đúng chính sách lưu.
- Có thông báo và sự đồng ý về ghi âm.
- Chạy được trên iPhone và Android thật.

## 11. VibeVoice

Nguồn Sao chỉ định: bài hướng dẫn của Tino và repo `microsoft/VibeVoice`, giấy phép MIT. Ghi nhận ngày 15/11/2026 từ README của repo và bài của Tino. Chưa chạy thử mô hình. Chi tiết kiểm repo ở `kho-repo.md`.

VibeVoice là bộ mô hình giọng nói mã nguồn mở của Microsoft, gồm cả nhận dạng và tổng hợp. Thực trạng hiện tại khác với ấn tượng từ tên gọi, nên đọc kỹ:

| Phần | Trạng thái | Tiếng Việt |
|---|---|---|
| VibeVoice-ASR, nhận dạng giọng nói | Dùng được. Chép lời tới 60 phút âm thanh trong một lượt, phân biệt người nói, có mốc thời gian, nạp được từ riêng, tinh chỉnh được | Tài liệu ghi hỗ trợ hơn 50 ngôn ngữ, có tiếng Việt, không cần chọn ngôn ngữ |
| VibeVoice-ASR-Streaming | Dùng được. Chép lời khi âm thanh đang tới | Như trên |
| VibeVoice-Realtime 0.5B, tổng hợp giọng nói | Dùng được, một giọng, gần thời gian thực | Chủ yếu tiếng Anh. Có giọng thử nghiệm cho 9 ngôn ngữ, không có tiếng Việt |
| VibeVoice-TTS bản dài nhiều người nói | Mã đã bị Microsoft gỡ từ 05/09/2025 vì bị dùng sai mục đích | Không dùng được |

Hệ quả cho việc của Sao:

- **Dùng được cho**: chép lời ghi âm tiếng Việt, ví dụ cuộc họp, cuộc gặp khách, ghi chú giọng nói dài, rồi đưa bản chữ cho agent tóm tắt và cập nhật CRM. Phân biệt người nói và mốc thời gian là điểm mạnh cho việc này.
- **Không dùng được cho**: cho app nói tiếng Việt. Phần đọc thành tiếng tiếng Việt vẫn phải dùng dịch vụ khác trong mục 4 và mục 5.
- **Điều kiện**: bản ASR chính có 7 tỷ tham số, cần máy có GPU NVIDIA. Không chạy được trên Cloudflare Workers hay trên điện thoại. Phải có một máy chủ GPU riêng hoặc thuê theo giờ, và có người trông. Repo có sẵn cách dựng thành dịch vụ API tương thích kiểu OpenAI qua vLLM để n8n hoặc Workers gọi tới.
- **Lợi thế**: âm thanh không rời khỏi máy của mình, hợp khi có ràng buộc dữ liệu không được gửi ra nước ngoài, và không tốn phí theo phút.
- **Cảnh báo của chính Microsoft**: đây là dự án nghiên cứu, không khuyến nghị dùng thương mại hay đưa vào chạy thật khi chưa kiểm thử thêm. Chưa có bản phát hành chính thức.
- **An toàn khi cài**: lệnh Docker trong tài liệu dùng `--privileged` và `--net=host`, cấp quyền rất rộng cho container. Chỉ chạy trên máy tách biệt, không chạy trên máy có dữ liệu khách. Cờ `--share` của bản demo tạo link công khai, không bật khi có dữ liệu thật.

Trước khi quyết định dùng VibeVoice-ASR cho một dự án: chạy bộ 30 tới 50 câu thử ở mục 5 và so với một dịch vụ trả phí. So cả chi phí thuê GPU với phí theo phút ở khối lượng thật. Với khối lượng nhỏ, dịch vụ trả phí thường rẻ và đỡ công trông coi hơn.
