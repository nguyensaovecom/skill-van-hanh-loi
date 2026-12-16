# Bảo mật và stress test — kiến thức chi tiết

Kèm theo skill `bao-mat-stress-test`. SKILL giữ luật và cổng kiểm; file này giữ lý do, ví dụ, số liệu, cách làm cụ thể trên stack mặc định (Cloudflare Workers, D1, R2, Durable Objects, PWA, có thể có vỏ Android).

## 1. Vì sao bộ test phải viết trước khi build

Nếu viết stress test và kiểm bảo mật sau khi code xong, bộ test bị uốn theo đúng cách đã code: chỉ kiểm những đường mình đã nghĩ tới, bỏ qua đúng những lỗ mình đã tạo. Kết quả xanh nhưng vô nghĩa. Viết trước, dựa trên brief và kiến trúc, bộ test mô tả hệ thống **phải** làm gì, rồi build để vượt qua nó. Thứ tự: thiết kế test → build → chạy lại chính bộ test đó. Bộ test đi vào `docs/SECURITY_TESTS.md` của dự án ngay ở pha kiến trúc.

## 2. Biến hệ thống và ID không lên frontend

Mọi thứ gửi xuống trình duyệt đều đọc được bằng dev tools (tab Network, Sources, Application). Quy tắc:
- Secret key, khóa ghi Hub, token nội bộ, chuỗi kết nối DB: chỉ ở backend, trong secret của nền tảng.
- API key công khai theo thiết kế (Firebase `google-services.json`, khóa publishable) phải giới hạn theo package hoặc domain, và không cấp quyền ghi rộng.
- `system_id` nhạy cảm, mã tenant nội bộ không nhúng cứng vào bundle; nếu client cần, cấp qua phiên đã xác thực, phạm vi hẹp.
- Không nhúng ID tuần tự đoán được làm khóa truy cập. Link bí mật dùng token ≥ 24 byte ngẫu nhiên.

## 3. env là env, client là client

- Backend đọc secret từ Cloudflare Workers secret / GitHub Secrets, không từ file commit.
- `.dev.vars`, `.env`, khóa ký app nằm ngoài git (có trong `.gitignore`).
- Frontend chỉ nhận biến công khai qua build-time config, không nhận secret. Vite chỉ phơi biến tiền tố `VITE_` — không đặt secret vào đó.
- Quét trước mỗi lần phát hành: `git grep -nE "BEGIN (RSA|EC|PRIVATE)|re_[A-Za-z0-9]{20}|AIza|private_key|sk-"`.

## 4. Hash mật khẩu

- Dùng Argon2id (ưu tiên) hoặc bcrypt. Trên Workers, dùng thư viện WASM Argon2 hoặc bcrypt thuần JS đã kiểm.
- Có salt riêng mỗi mật khẩu; cost đủ cao để chậm với kẻ tấn công nhưng chịu được tải thật.
- Không tự cuộn SHA/MD5. Không lưu plaintext, không log mật khẩu.
- Nếu dùng link đăng nhập email thay mật khẩu: mã một lần, hết hạn ngắn, GET không đốt mã (chống trình quét link hộp thư).

## 5. Rate limit và session

- Trang login và mọi đường không cần đăng nhập có rate limit theo IP (Durable Object đếm, hoặc KV), cộng Turnstile khi cần.
- Session có thời hạn tuyệt đối và thời hạn nghỉ; refresh token xoay vòng; đăng xuất thu hồi phiên ngay (danh sách thu hồi hoặc phiên trong DO).
- Cookie phiên: `HttpOnly`, `Secure`, `SameSite=Lax` hoặc `Strict`. Rời nhóm / đổi vai thì phiên cũ hết hiệu lực.

## 6. Debug log, lỗi, stack

- Trước khi public: tắt mọi `console.log` lộ dữ liệu, xóa endpoint debug, tắt source map public nếu lộ logic nhạy cảm.
- Người dùng chỉ thấy thông báo lỗi gọn, có mã lỗi để đối chiếu log. Stack, câu query, tên bảng, đường dẫn nội bộ chỉ vào log server.
- Log sự kiện không chứa email, token, mã OTP, mật khẩu.

## 7. Upload file: ảnh, video

- Giới hạn loại file theo allowlist, kiểm cả phần mở rộng lẫn nội dung (magic bytes), không tin `content-type` client khai.
- Ảnh: nén và lưu dạng **webp**. Video: nén; giới hạn **20MB** mỗi file.
- Video quá 20MB: không up trực tiếp — nhận **link Facebook / YouTube / TikTok**, nhúng ở chế độ tự play và không dính phụ đề (dùng tham số nhúng của từng nền tảng để tắt phụ đề và bật autoplay/muted).
- Chống `../`, `%2e%2e`, khóa của nhóm khác; phục vụ lại tệp với đúng `content-type` và `X-Content-Type-Options: nosniff`.
- SVG có thể chứa script: nếu nhận SVG thì làm sạch, hoặc chỉ phục vụ như tải về, không render inline.

## 8. Validate ở server

Client validate chỉ để trải nghiệm; kẻ tấn công gọi thẳng API bỏ qua client. Mọi ràng buộc (kiểu, độ dài, miền giá trị, quyền, bất biến nghiệp vụ) kiểm lại ở server. Test: gửi JSON hỏng, sai kiểu, thiếu trường, thừa trường, số âm/`NaN`/`Infinity`, chuỗi 10.000 ký tự, `<script>`, chuỗi phải-sang-trái.

## 9. IDOR và leo quyền

- **IDOR:** mọi đường API có mã trong URL — đọc, sửa, xóa, mở kênh realtime, tải tệp. Dùng tài khoản C (ngoài nhóm) đổi `123`→`124` gọi vào dữ liệu của A, B. Phải 403/404, không lộ dữ liệu.
- **Leo quyền:** lấy nick thường gọi mọi API quản trị và mở trang admin. Phân quyền kiểm ở server theo vai, không dựa vào ẩn nút ở client. Thử cả rời nhóm rồi dùng phiên cũ, sửa/hoàn tác dữ liệu người khác tạo.

## 10. Injection và query

- Query DB **parameterized**, không nối chuỗi SQL. D1 dùng `prepare().bind()`. Postgres dùng tham số `$1`.
- Không dựng câu lệnh shell, HTML, hay truy vấn từ chuỗi người dùng nối vào.
- Chèn mã kiểm cả nơi hiện ra: giao diện, email, thông báo đẩy, trang server sinh.

## 11. HTTPS, header, CORS, cookie

- Mọi redirect ép `https://`; chặn open redirect (`return=https://evil.com`, `//evil.com`, `/\evil.com`).
- Security header: `Strict-Transport-Security`, `X-Frame-Options: DENY` (hoặc `frame-ancestors`), `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy` chỉ bật quyền cần, Content-Security-Policy (thử kỹ khi có vỏ native).
- CORS: chỉ allowlist đúng domain cần, không `*` cho API có cookie.
- Cookie: `HttpOnly` + `Secure` + `SameSite`. CSRF: yêu cầu ghi `Origin` lạ → 403; ghi không phải JSON → 415.

## 12. Database và hạ tầng

- DB không mở public; chỉ Worker/backend truy cập. Postgres sau private network, không phơi cổng ra Internet.
- DB user cấp quyền tối thiểu: app chỉ cần đọc/ghi bảng nghiệp vụ thì không cấp quyền DDL hay superuser.
- Lớp ngoài cùng: web qua Cloudflare (proxy cam), bật chống DDOS, WAF rule cơ bản, bot fight khi cần.
- Backup tự động (D1 export định kỳ, R2 versioning, Postgres snapshot) và theo dõi lỗi (Hub giám sát + cảnh báo Telegram). Luôn đưa code lên GitHub và deploy lên Cloudflare.

## 13. Chọn tầng dữ liệu

- **App nhỏ, đơn giản:** D1 (SQLite serverless), đủ cho vận hành nhẹ.
- **App phức tạp:** R2 cho tệp, log thô, dữ liệu lớn.
- **Nhiệm vụ quan trọng:** R2 kết hợp PostgreSQL — Postgres cho giao dịch chặt, toàn vẹn, truy vấn phức tạp; R2 cho tệp và lưu trữ.

## 14. Chịu tải (stress test)

Dùng k6 hoặc autocannon, chỉ trên local hoặc giờ thấp điểm, với D1/môi trường thử riêng:
- Trang tĩnh: 200 người trong 1 phút, phản hồi < 300ms.
- API sau đăng nhập: 50 người liên tục, theo dõi lỗi D1 và trần CPU Worker.
- Realtime: 20 phòng × 2 người viết 5 phút, độ trễ < 300ms.
- Bốn bài chuẩn: tải đều, đỉnh, ngâm, tìm trần. Xem kết quả trên Hub.
- Ước tính request/người/ngày × số người so với hạn mức miễn phí của Workers, D1, R2, DO, Resend, FCM; bật cảnh báo chi phí trước khi mở cho người ngoài.

## 15. Skill bảo mật ngoài

- **`cloudflare/security-audit-skill`** (MIT, Vàng): audit theo bề mặt (web, API, desktop/mobile IPC, supply chain). Dùng làm cố vấn ở đầu và đao phủ ở cuối cho app Cloudflare. Chạy `kiem-tra-repo` trước khi cập nhật bản mới.
- **`SnailSploit/claude-red`** (MIT, Đỏ — dual-use): 78 skill phương pháp red-team (web, AD, cloud, container, exploit-dev...). Nội dung quét ra Đỏ vì chứa payload mẫu (reverse shell, `curl|bash`). Luật dùng: **chỉ phương pháp, cho kiểm thử có ủy quyền trên hệ của Sao**; không chép payload vào skill hay sản phẩm; không dùng ngoài phạm vi được phép. Cài tách riêng cấp user, không trộn vào skill lõi.

## 16. Các repo chưa cài

- **`vxcontrol/pentagi`**: không phải skill mà là nền tảng pentest tự host (Go + React + Docker, ~156MB), quét ra Đỏ. Để dành cho `tu-host-phan-he` khi Sao cần một hệ pentest tự động chạy nền; không drop-in làm skill.
- **`QwinkleTee/fastsh`**: shell/CLI viết bằng Rust cho agent. Đa số "finding" khi quét là test SSRF/env của chính nó. Đánh giá: xem `sao-home/docs/00-quy-trinh-nap-repo-va-so-repo.md` mục đánh giá fastsh trước khi quyết cài.
