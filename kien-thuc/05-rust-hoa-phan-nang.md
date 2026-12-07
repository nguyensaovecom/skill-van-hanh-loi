# Chuyển phần chạy nặng sang Rust và chứng minh hiệu quả cho khách

Cập nhật: 22/11/2026, bổ sung luật dùng của Sao · Hệ chuyên môn: Build app
Dùng cho skill: rust-hoa-phan-nang, build-app-van-hanh
Nguồn: repo erkamyaman/rust-anything tại commit d964bdc, bản 3.2.0

## Kết luận

rust-anything ghi lại mọi câu trả lời của code cũ, kể cả với đầu vào lạ, làm thành đáp án chuẩn. Claude viết lại phần chậm bằng Rust và không được coi là xong cho tới khi mọi câu trả lời khớp đáp án, cổng kiểm qua, và phép đo cho thấy bản mới không chậm hơn khi chạy đúng cách nơi gọi đang gọi. Phần còn lại của app giữ nguyên.

Quan trọng nhất: Rust chỉ làm nhanh phần **tính toán nặng trên CPU**. App chậm vì truy vấn database, gọi API ngoài hay chờ mạng thì Rust không cứu được; sửa bằng kiến trúc dữ liệu ở tài liệu 04 nền tảng. Luôn đo trước khi quyết định.

## Khi nào nên Rust hóa

| Dấu hiệu | Nên Rust hóa | Không nên |
| --- | --- | --- |
| Profile cho thấy một hàm chiếm phần lớn thời gian CPU | Có | |
| Tính giá, tính hoa hồng, xếp lịch, tối ưu tuyến với dữ liệu lớn | Có | |
| Xử lý ảnh, nén file, phân tích file lớn, tạo báo cáo hàng chục nghìn dòng | Có | |
| Chạm giới hạn CPU của Worker | Cân nhắc, sau khi đã tối ưu thuật toán | |
| Chậm vì chờ D1, KV, API ngoài | | Không, sửa truy vấn và cache |
| Code thay đổi hằng tuần theo nghiệp vụ | | Không, chi phí giữ hai ngôn ngữ cao |

## Cách rust-anything làm việc

Hỗ trợ TypeScript và JavaScript, Python, C, Go, Ruby, Java. Cầu nối giữa code cũ và Rust tùy ngôn ngữ: napi-rs hoặc wasm cho TypeScript, PyO3 cho Python, C ABI, cgo, magnus cho Ruby, JNI cho Java. Nơi gọi giữ nguyên API.

Các bước:

0. **Profile:** chạy app với tải thật để tìm hàm đáng chuyển.
1. **Phân tích và chọn đơn vị:** một hàm hoặc một module có thể tách.
2. **Bắc cầu:** tạo crate Rust và lớp nối với code cũ.
3. **Ghi đáp án:** chạy code cũ với các ca sinh tự động cộng với các lời gọi thật mà tải tạo ra, lưu mọi đầu vào và đầu ra.
4. **Viết Rust**, build, so khớp với đáp án.
5. **Cổng kiểm:** mọi ca khớp, cổng qua, đo tốc độ khi gọi theo đúng cách thật. Chỉ khi đạt mới bật bản Rust; có lệnh tắt để quay về bản cũ.
6. **Báo cáo:** lệnh `report` sinh `report/REPORT.md` và `report/card.svg` có số đo thật, dùng để gửi khách.

Chế độ nhanh: lệnh `go -- <lệnh chạy app>` làm từ bước 0 tới bước 5 cho hàm nóng nhất trong một lần.

Chế độ cả app: ghi lại hành vi toàn app, đặt một cửa vào bằng Rust trước app cũ, chuyển từng đơn vị, rồi nhấc thành một chương trình Rust độc lập. Áp dụng cho CLI, HTTP server, thư viện.

## Bước mọi người hay bỏ qua

Đáp án chỉ tốt bằng dữ liệu đã ghi. Phải đưa **đầu vào thật của người dùng** vào bước ghi: dữ liệu khách đã che thông tin cá nhân, file thật, các ca biên như số âm, chuỗi rỗng, tiếng Việt có dấu, múi giờ, số tiền lớn. Thiếu ca nào thì bản Rust có thể sai ở ca đó mà cổng vẫn xanh.

## Đặt vào stack của Sao

- **Worker trên Cloudflare:** Rust chạy dưới dạng wasm gọi từ Worker JavaScript, hoặc viết Worker bằng Rust qua `workers-rs`. Gói napi-rs không chạy trong Worker. Kiểm giới hạn kích thước Worker và CPU của gói đang dùng trước khi đưa wasm lớn lên.
- **Server Node hoặc máy chạy việc nền:** dùng napi-rs, nhanh nhất.
- **Script Python xử lý dữ liệu:** dùng PyO3.
- Bản Rust nằm trong repo của app, thư mục `rust/<tên>-rs/`, có test riêng và chạy trong CI.

## Quy trình làm phiên bản mới cho khách

1. Đo bản hiện tại với tải giống thật, ghi lại thời gian xử lý ở mức p50, p95, p99, CPU, bộ nhớ.
2. Rust hóa trong một git worktree riêng, bản cũ vẫn chạy.
3. Ghi đáp án bằng dữ liệu thật đã che, chạy cổng kiểm tới khi qua.
4. Chạy lệnh đo so sánh bản cũ và bản mới trên cùng máy, cùng tải.
5. Chạy song song ở môi trường thử: hai bản cùng nhận yêu cầu, so kết quả, chỉ bản cũ trả lời người dùng.
6. Gửi khách báo cáo: phần nào đã chuyển, nhanh hơn bao nhiêu lần ở từng mức đo, số ca đã kiểm khớp, cách quay về bản cũ.
7. Bật bản mới theo phần trăm người dùng, theo dõi trên Hub, rồi mới bật toàn bộ.

## Luật dùng do Sao đặt

- Chỉ chạy rust-anything khi Claude đã đo và đánh giá một hệ thống là nặng, đưa lời khuyên kèm số đo, và Sao đồng ý cho đúng app đó.
- Chỉ dùng để code lại chính app đang xây. Không ảnh hưởng các dự án, nhiệm vụ và phiên làm việc khác.
- Vì vậy **không chạy `rust-anything setup`**. Lệnh đó ghi MCP server vào `~/.claude.json` và chép skill vào `~/.claude/skills/`, tức là gắn vào mọi phiên Claude Code trên máy; nó cũng sửa cấu hình của Codex, Cursor, Gemini, OpenCode. Không có tùy chọn cài riêng cho một dự án.

## Cài đặt theo phạm vi một dự án

1. Cài Rust theo hướng dẫn trên rust-lang.org.
2. `cargo install rust-anything --version 3.2.0`. Lệnh này chỉ đặt chương trình lên máy, không tự chạy và không sửa cấu hình agent nào.
3. Trong repo của đúng app cần Rust hóa, tạo tệp `.mcp.json` ở gốc repo:

   ```json
   { "mcpServers": { "rust-anything": { "command": "rust-anything", "args": ["mcp"] } } }
   ```

   Claude Code chỉ nạp MCP server này khi mở đúng repo đó, và sẽ hỏi Sao duyệt lần đầu.
4. Không cần cài skill của rust-anything; skill `rust-hoa-phan-nang` đã chứa quy trình. Có thể dùng thẳng CLI thay cho MCP.
5. `rust-anything doctor` khi có bước hỏng vì thiếu môi trường.
6. Xong việc thì xóa `.mcp.json` hoặc giữ lại trong repo app đó; các repo khác không bị ảnh hưởng.

## Kết quả kiểm

| Repo | Kết luận | Ghi chú |
| --- | --- | --- |
| erkamyaman/rust-anything @ d964bdc | Vàng | MIT. Phát hiện nghiêm trọng duy nhất là chuỗi gợi ý lệnh cài Rust trong `doctor`, không tự chạy. 52 phát hiện đọc tệp cấu hình đều là lệnh `setup` ghi cấu hình MCP vào tệp của các agent, đúng như tài liệu mô tả. Có một tệp thư viện nhị phân trong thư mục demo, không nằm trong gói cài. Vàng vì `setup` sửa tệp cấu hình của Claude Code và các agent khác |
