---
name: "rust-hoa-phan-nang"
description: "Đánh giá một hệ thống Sao đang xây có nặng tới mức cần Rust hóa không, khuyên Sao kèm số đo, và khi Sao đồng ý thì chuyển phần nặng của đúng app đó sang Rust bằng rust-anything, kiểm khớp bản cũ, đo và làm báo cáo so sánh cho khách. Dùng khi Sao nói app chậm, hệ thống nặng, tối ưu hiệu năng, Rust, rust-anything, so sánh bản cũ bản mới. Luôn nạp cùng bộ ba skill lõi."
---

# Rust hóa phần nặng

Phân hệ của hệ chuyên môn Build app. Luôn chạy cùng `kien-truc-he-thong-van-hanh`, `build-app-van-hanh`, `do-luong-hanh-vi`.

## Luật nền

0. **Chỉ chạy khi đã đánh giá và Sao đồng ý.** Claude đo hệ thống, kết luận có nặng tới mức cần Rust hóa không, đưa lời khuyên kèm số đo và phần sẽ chuyển. Chỉ cài và chạy rust-anything sau khi Sao đồng ý, và chỉ cho đúng app đang xây đó. Không đụng tới dự án, nhiệm vụ hay phiên làm việc khác.
1. **Đo trước, quyết sau.** Profile với tải giống thật. Chỉ Rust hóa hàm chiếm phần lớn thời gian CPU.
2. **Rust không cứu được chờ I/O.** Chậm vì D1, KV, API ngoài thì sửa truy vấn, cache, kiến trúc dữ liệu theo mục Thuật toán và kiến trúc để scale của `kien-truc-he-thong-van-hanh`. Nói thẳng với Sao khi Rust không phải câu trả lời.
3. **Không xong khi chưa khớp đáp án.** Một đơn vị chỉ xong khi mọi ca ghi lại đều khớp, `gate` qua, và `bench` cho thấy không chậm hơn khi gọi đúng cách thật.
4. **Đáp án tốt bằng dữ liệu đã ghi.** Bắt buộc ghi cả đầu vào thật đã che thông tin cá nhân và ca biên: số âm, chuỗi rỗng, tiếng Việt có dấu, múi giờ, số tiền lớn, file lỗi.
5. **Một đơn vị mỗi lần,** kể cả khi mục tiêu là cả app. Luôn có lệnh tắt để quay về bản cũ.
6. **Không Rust hóa code đổi hằng tuần theo nghiệp vụ.** Chi phí giữ hai ngôn ngữ cao hơn lợi.

## Quy trình

Chế độ nhanh cho một lệnh chậm: `rust-anything go -- <lệnh chạy app>`, viết Rust theo `TASK.md` nó sinh ra, rồi chạy lại đúng lệnh đó để build, so khớp, qua cổng và bật.

Chế độ đầy đủ: `profile`, `analyze`, `bridge`, `record`, `build`, `diff`, `bench`, `gate`, `enable`, `report`. Cả app: `app record`, `app front-door`, chuyển từng đơn vị, `app lift`. Mọi bước có bản MCP qua `rust-anything mcp`.

Cầu nối theo ngôn ngữ: napi-rs hoặc wasm cho TypeScript, PyO3 cho Python, C ABI, cgo, magnus, JNI. Trong Worker của Cloudflare chỉ dùng wasm hoặc `workers-rs`, không dùng napi-rs; kiểm giới hạn kích thước Worker và CPU của gói đang dùng trước khi đưa wasm lớn lên. Bản Rust nằm ở `rust/<tên>-rs/` trong repo app, có test trong CI.

## Làm phiên bản mới cho khách

1. Đo bản hiện tại: p50, p95, p99, CPU, bộ nhớ, cùng máy cùng tải.
2. Làm trong git worktree riêng, bản cũ vẫn chạy.
3. Ghi đáp án bằng dữ liệu thật đã che, chạy cổng tới khi qua.
4. Đo so sánh bằng `bench`, sinh `report/REPORT.md` và `report/card.svg` bằng `report`.
5. Chạy song song ở môi trường thử: hai bản cùng nhận yêu cầu, chỉ bản cũ trả lời, so kết quả.
6. Gửi khách báo cáo gồm phần đã chuyển, nhanh hơn bao nhiêu lần ở từng mức đo, số ca đã khớp, cách quay về.
7. Bật theo phần trăm người dùng, theo dõi trên Hub, rồi mới bật toàn bộ.

Chỉ đưa con số đã đo vào báo cáo, không dùng con số quảng cáo như "nhanh gấp 20 lần".

## Cài đặt

Cài theo phạm vi một dự án, chỉ sau khi Sao đồng ý:

- Cài Rust theo hướng dẫn trên rust-lang.org.
- `cargo install rust-anything --version 3.2.0`. Lệnh này chỉ đặt chương trình lên máy, không sửa cấu hình agent nào.
- **Không chạy `rust-anything setup`.** Lệnh đó gắn MCP server và skill vào mọi phiên Claude Code trên máy, và sửa cấu hình của Codex, Cursor, Gemini, OpenCode; không có tùy chọn cài riêng một dự án.
- Trong repo của đúng app cần Rust hóa, tạo `.mcp.json` ở gốc repo: `{ "mcpServers": { "rust-anything": { "command": "rust-anything", "args": ["mcp"] } } }`. Claude Code chỉ nạp server này khi mở đúng repo đó. Hoặc dùng thẳng CLI, không cần MCP.
- Không cài skill của rust-anything; skill này đã có quy trình.
- `rust-anything doctor` khi có bước hỏng vì thiếu môi trường.
- Ghim phiên bản đã kiểm: 3.2.0, commit d964bdc.

## Kho kiến thức

Đọc `kien-thuc/05-rust-hoa-phan-nang.md` trong repo `nguyensaovecom/skill-van-hanh-loi`; không được thì tìm Google Doc "Build app 05 · Rust hóa phần nặng" trên Drive. Cập nhật kiến thức: theo `sao-home/docs/cap-nhat-skill.md` (sửa trong repo GitHub, không cập nhật thẻ skill trên claude.ai hay Google Doc).