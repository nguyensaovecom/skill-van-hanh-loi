# Trang hướng dẫn sử dụng trong app và sơ đồ quy trình

Cập nhật: 22/11/2026 · Hệ chuyên môn: Build app
Dùng cho skill: build-app-van-hanh, do-luong-hanh-vi
Nguồn: repo tt-a1i/archify tại commit 8509a3d, bản 3.2 ngày 18/10/2026

## Kết luận

App nào giao cho người dùng cũng có trang hướng dẫn trong app, viết theo quy trình chứ không theo màn hình. Mỗi quy trình có một sơ đồ đúng loại và các bước ghi rõ ai làm, bấm vào đâu, thấy gì. Sơ đồ dựng bằng skill Archify, xuất ra SVG hoặc PNG để nhúng vào app. Trang hướng dẫn được đo bằng sự kiện để biết bước nào người dùng hay vấp.

## Cấu trúc trang hướng dẫn

| Phần | Nội dung | Ghi chú |
| --- | --- | --- |
| Bắt đầu nhanh | Ba bước đầu tiên để người mới làm được việc chính | Có trong lần mở app đầu tiên |
| Theo vai trò | Sale, quản lý, kế toán, quản trị: mỗi vai thấy những quy trình của mình | Lọc theo quyền của tài khoản đang đăng nhập |
| Theo quy trình | Mỗi quy trình một trang: sơ đồ, các bước, lỗi hay gặp | Phần chính |
| Trạng thái và ý nghĩa | Mỗi trạng thái của lead, deal, đơn nghĩa là gì, ai đổi được | Sơ đồ vòng đời |
| Câu hỏi hay gặp | Lấy từ câu hỏi thật của người dùng | Cập nhật sau mỗi đợt hỗ trợ |
| Có gì mới | Thay đổi theo phiên bản, viết cho người dùng | Lấy từ CHANGELOG |

Mỗi màn hình có nút `?` mở đúng bước hướng dẫn liên quan, không mở trang chung.

## Chọn loại sơ đồ

Archify có 10 loại sơ đồ. Ánh xạ sang tình huống trong app của Sao:

| Câu hỏi người dùng | Loại sơ đồ | Ví dụ |
| --- | --- | --- |
| Việc này đi qua những bước nào, ai duyệt | Workflow | Quy trình duyệt báo giá, quy trình nhận lead |
| Ai gửi gì cho ai, theo thứ tự nào | Sequence | Sale, khách, kế toán qua lại khi chốt đơn |
| Bản ghi này đang ở đâu, đi tiếp được tới đâu | Lifecycle | Trạng thái lead, deal, đơn hàng, yêu cầu hỗ trợ |
| Tiền hoặc chứng từ đi đâu | Dataflow | Hóa đơn từ đơn hàng sang kế toán sang báo cáo |
| Hệ thống gồm những phần nào | Architecture | Trang tổng quan cho quản lý và người bàn giao |
| Dữ liệu gồm những bảng nào | ERD | Chỉ cho tài liệu kỹ thuật, không cho người dùng cuối |
| Menu và tính năng xếp ra sao | Tree | Bản đồ tính năng |
| Chuyện gì xảy ra khi nào | Timeline | Lịch sử phiên bản, báo cáo sự cố |
| Thời gian tiêu vào đâu | Waterfall | Phân tích vì sao một thao tác chậm |

Với chủ đề đời thường, Archify vẫn dùng các loại trên nhưng đặt tên và biểu tượng theo ngôn ngữ của người đọc.

## Luật viết một quy trình

1. Kết luận trước: quy trình này để làm gì, xong thì có kết quả gì.
2. Tối đa 7 bước. Dài hơn thì tách thành hai quy trình.
3. Mỗi bước có ba ý: ai làm, bấm vào đâu, thấy kết quả gì.
4. Gọi tên nút, tên trường đúng như trên giao diện, in đậm.
5. Ảnh chụp có đánh số trùng với số bước. Che dữ liệu thật của khách.
6. Cuối trang có mục lỗi hay gặp: dấu hiệu, nguyên nhân, cách xử lý.
7. Không giải thích kỹ thuật. Người dùng cần biết làm gì, không cần biết hệ thống chạy ra sao.

## Dựng trong app

- Nội dung hướng dẫn là markdown trong repo của app, ở `docs/huong-dan/`, mỗi quy trình một tệp. Sơ đồ xuất SVG đặt cạnh tệp.
- App có đường dẫn `/huong-dan`, tìm kiếm được, đọc được trên điện thoại.
- Mỗi lần mở hướng dẫn phát sự kiện `guide_viewed` kèm tên quy trình và bước. Sự kiện về Hub theo chuẩn của skill do-luong-hanh-vi. Bước nào được mở nhiều ngay sau một lỗi là bước giao diện cần sửa.
- Cập nhật hướng dẫn là một cổng phát hành: tính năng mới chưa có hướng dẫn thì chưa giao.

## Dùng Archify

Archify là skill cho Claude Code, Codex, Cursor và OpenCode, khoảng 96.500 sao, giấy phép Apache 2.0, các bản cũ vẫn giữ quyền theo MIT.

- **Cách cài:** tải `archify.zip` từ repo rồi tải lên Claude.ai thành một skill riêng; hoặc chép thư mục `archify/` vào `~/.claude/skills/` của Claude Code. Không cần cài thêm gói nào bên trong skill.
- **Đầu ra:** một tệp HTML độc lập, chạy được khi không có mạng, có giao diện sáng tối và chuyển động. Xuất được PNG, WebP, JPG, PDF và SVG để nhúng vào app.
- **Kiểm tự động:** lệnh `finalize` chạy kiểm hợp lệ, kiểm nguồn gốc và kiểm trên trình duyệt thật trước khi giao. Qua kiểm tự động chưa phải là đã xem bằng mắt; báo đúng như vậy.
- **Đọc từ code:** khi vẽ sơ đồ của một codebase thật, Archify đọc mã nguồn làm bằng chứng cho từng thành phần.
- **Chế độ trang giải thích:** biến một câu trả lời thành một trang có kết luận trước, các ô nội dung và sơ đồ. Chỉ bật chế độ tự động khi Sao muốn, vì nó ghi một dòng vào tệp luật chung của agent.

## Kết quả kiểm

| Repo | Kết luận | Ghi chú |
| --- | --- | --- |
| tt-a1i/archify @ 8509a3d | Xanh | Apache 2.0. Không có script tự chạy khi cài, không có hook. Các phát hiện của máy nằm ở test và workflow CI; tệp `explainer/sources.mjs` chứa danh sách tệp bí mật để né khi đọc repo, là cơ chế bảo vệ. Lưu ý: Archify có thể tự kiểm bản mới và gửi kèm địa chỉ IP, thời gian; đặt biến môi trường `ARCHIFY_UPDATE_CHECK_DISABLED=1` để tắt. Không dùng các lệnh cài qua `npx`, vì sẽ tải mã mới chưa kiểm |
