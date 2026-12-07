# Tư duy coding thời đại mới: người quyết, agent viết

Đọc file này khi bắt đầu một dự án, hoặc khi Sao hỏi về cách làm việc với AI để viết app và web. Nó là phần tư duy đứng sau `quy-trinh-build.md`.

## Mục lục
1. Điều gì đã đổi
2. Bảy nguyên tắc
3. Spec là sản phẩm chính
4. Quản lý ngữ cảnh
5. Vòng phản hồi
6. Phân biệt bản thử và bản thật
7. Việc của người, việc của agent
8. Các bẫy hay gặp

## 1. Điều gì đã đổi

Viết code không còn là phần đắt. Phần đắt là: biết xây cái gì, mô tả đủ rõ để máy xây đúng, và kiểm được thứ máy xây ra có đúng không. Người làm app giỏi thời này giống một kiến trúc sư kiêm giám sát công trình hơn là một thợ xây.

Hệ quả:

- Thời gian dồn về hai đầu: làm rõ bài toán ở đầu, nghiệm thu ở cuối. Phần giữa do agent làm.
- Thứ giữ lại lâu dài là spec, test, quyết định và dữ liệu. Code có thể viết lại, những thứ kia thì không.
- Tốc độ không còn là giới hạn, nên kỷ luật trở thành giới hạn. Dễ sinh ra nhiều code hơn mức mình hiểu và trông coi được.

## 2. Bảy nguyên tắc

1. **Ý định trước, code sau.** Mỗi việc bắt đầu bằng một mô tả kết quả mong muốn và cách biết là xong. Không bắt đầu bằng hãy viết cho tôi.
2. **Lát mỏng, chạy được, kiểm được.** Chia việc tới mức mỗi lát kiểm xong trong vài phút. Lát to thì sai ở đâu không ai biết.
3. **Máy phải tự kiểm được.** Có test, có lệnh chạy, có ảnh chụp màn hình. Agent có vòng phản hồi thì tự sửa, không có thì đoán.
4. **Ngữ cảnh là nguyên liệu.** Agent chỉ giỏi bằng thứ nó được đọc. Tài liệu dự án ngắn, đúng, cập nhật quan trọng hơn câu lệnh hay.
5. **Hiểu thứ mình giao.** Không cần đọc từng dòng, nhưng phải hiểu kiến trúc, dữ liệu đi đâu, và kiểm được hành vi. Không hiểu thì không trông được.
6. **Đơn giản là tính năng.** Agent hay thêm lớp trừu tượng, tùy chọn, xử lý cho tình huống không có thật. Yêu cầu cách đơn giản nhất chạy được, và xóa thứ thừa.
7. **Chuyện gì lặp lại thì đóng gói.** Quy trình làm ba lần thành skill. Lỗi gặp hai lần thành một dòng luật trong CLAUDE.md.

## 3. Spec là sản phẩm chính

Trong bộ skill của Sao, spec chính là Build Brief. Một spec tốt cho agent có:

- Bối cảnh trong vài dòng: ai dùng, để làm gì.
- Hành vi mong muốn viết dạng kiểm được: khi A thì B.
- Ví dụ cụ thể với dữ liệu thật, gồm cả ca khó.
- Phạm vi: làm gì, không làm gì.
- Ràng buộc: stack, quy ước, thứ không được đụng.
- Thế nào là xong: kịch bản nghiệm thu.

Spec sống trong repo và được sửa khi thực tế đổi. Khi code và spec lệch nhau, đó là lỗi cần xử lý, không phải chuyện bình thường.

Cách viết spec nhanh mà không sót: để agent chất vấn mình. Đưa ý tưởng thô, yêu cầu agent hỏi từng câu cho tới khi hết điểm mơ hồ, rồi mới viết spec. Skill `brief-app` làm phần thu thập, `/grill-with-docs` của bộ Matt Pocock làm phần chất vấn.

## 4. Quản lý ngữ cảnh

- Một phiên một việc. Việc mới thì phiên mới, đọc tệp bàn giao để lấy lại ngữ cảnh.
- Tệp CLAUDE.md ngắn và chỉ chứa điều agent không tự suy ra được.
- Thuật ngữ nghiệp vụ để trong một tệp từ điển. Cùng một thứ luôn gọi cùng một tên trong code, dữ liệu và tài liệu.
- Việc tìm kiếm rộng giao cho agent phụ để phiên chính không bị loãng.
- Kiến thức về thư viện và dịch vụ cũ rất nhanh: yêu cầu agent tra tài liệu hiện hành thay vì nhớ.
- Khi phiên đã dài và agent bắt đầu quên hoặc lặp, chốt lại bằng tệp bàn giao rồi mở phiên mới.

## 5. Vòng phản hồi

Xếp theo độ nhanh, dùng càng nhiều tầng càng tốt:

| Tầng | Bắt được | Thời gian |
|---|---|---|
| Kiểm kiểu và lint | Lỗi gõ, lỗi kiểu dữ liệu | Giây |
| Test luật nghiệp vụ | Sai logic | Giây |
| Chạy thử và chụp màn hình | Giao diện vỡ, luồng gãy | Phút |
| Kịch bản nghiệm thu trên môi trường thử | Lệch yêu cầu | Phút tới giờ |
| Người dùng thật dùng thử | Sai bài toán | Ngày |

Tầng cuối là tầng duy nhất phát hiện được việc xây đúng một thứ không ai cần. Vì vậy giao bản dùng được cho người thật càng sớm càng tốt.

## 6. Phân biệt bản thử và bản thật

| | Bản thử ý tưởng | Bản dùng thật |
|---|---|---|
| Mục đích | Trả lời một câu hỏi: có đáng làm không, trông thế nào | Chạy công việc thật |
| Cách làm | Nhanh, bỏ qua test, dữ liệu giả | Theo đủ quy trình build |
| Dữ liệu | Không có dữ liệu thật của khách | Có phân quyền, sao lưu, log |
| Số phận | Dùng xong bỏ | Được trông coi |

Lỗi đắt nhất là để bản thử lớn dần thành bản thật. Khi bản thử đã trả lời xong câu hỏi, viết Build Brief và dựng lại cho đàng hoàng.

## 7. Việc của người, việc của agent

| Người giữ | Agent làm |
|---|---|
| Chọn bài toán và thứ tự ưu tiên | Đề xuất phương án, chỉ ra đánh đổi |
| Quyết định về dữ liệu, tiền, quyền, pháp lý | Viết code, test, tài liệu |
| Duyệt spec và nghiệm thu | Chất vấn spec, tự kiểm trước khi giao |
| Hiểu người dùng thật | Tổng hợp phản hồi, tìm mẫu lặp lại |
| Chịu trách nhiệm khi hệ thống sai | Báo sớm khi thấy rủi ro |

## 8. Các bẫy hay gặp

- Giao việc mơ hồ rồi sửa tới sửa lui. Mười phút làm rõ đầu bài rẻ hơn một giờ sửa.
- Nhận code chạy được mà không ai hiểu. Yêu cầu agent giải thích kiến trúc và lý do trong vài dòng.
- Thêm tính năng không ai xin. Mỗi tính năng phải truy được về một dòng trong Build Brief.
- Không có test rồi sợ sửa. Luật nghiệp vụ không có test thì mọi thay đổi là đánh bạc.
- Tin câu đã xong của agent. Xong là khi kịch bản nghiệm thu chạy qua trước mắt mình.
- Dán khóa và dữ liệu khách vào chat hay repo.
- Cài công cụ theo trào lưu. Mỗi repo, plugin đi qua `kiem-tra-repo`, và chỉ cài khi dự án cần.

## 9. Modern Web Guidance: viết web theo nền tảng hiện đại

Nguồn Sao chỉ định: `GoogleChrome/modern-web-guidance-src`, do các đội Chrome, Edge, Firefox và MDN cùng trông coi. Chi tiết kiểm repo ở `kho-repo.md`.

Vấn đề nó giải: mô hình AI học từ rất nhiều code cũ nên hay viết theo mẫu cũ, ví dụ kéo thư viện JavaScript nặng cho việc trình duyệt nay đã làm sẵn. Bộ này đưa hướng dẫn ngắn, đúng trọng tâm vào ngữ cảnh của agent lúc đang viết.

Ba hướng nó kéo agent về:

- **Dùng API có sẵn của trình duyệt** trước khi nghĩ tới thư viện: hộp thoại và popover gốc, định vị theo phần tử neo, container query, chuyển cảnh giữa các trạng thái, animation theo cuộn.
- **Hiệu năng và dễ tiếp cận nhờ nền tảng**: API gốc được trình duyệt tối ưu và có sẵn hỗ trợ bàn phím, trình đọc màn hình.
- **Dự phòng có trách nhiệm**: khi trình duyệt cũ chưa hỗ trợ thì dùng phương án nhẹ, không nhồi polyfill nặng.

Cách dùng trong quy trình build:

1. Trước khi viết bất kỳ HTML, CSS hay JavaScript phía trình duyệt nào, nạp skill `modern-web-guidance` nếu có trong phiên. Trong Claude của Sao skill này đã có sẵn.
2. Trên Claude Code chưa cài: `npx modern-web-guidance@latest install`. Dùng thử không cần cài: `npx modern-web-guidance@latest search "<việc cần làm>"` rồi `retrieve "<mã bài>"`.
3. Với code giao diện đã có: `npx modern-web-guidance@latest legacy-scan .` để tìm mẫu cũ nên thay.
4. Các nhóm hướng dẫn liên quan trực tiếp tới việc của Sao: PWA, biểu mẫu, hiệu năng, hành vi và thành phần giao diện, bảo mật.

Điểm cần nhớ: API mới có mức hỗ trợ khác nhau giữa các trình duyệt, và người dùng ở Việt Nam còn dùng nhiều máy Android đời cũ cùng trình duyệt nhúng của Zalo. Với mỗi API mới, kiểm mức hỗ trợ và có phương án dự phòng trước khi dựa vào nó cho luồng chính.
