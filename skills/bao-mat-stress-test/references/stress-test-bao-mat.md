# Kế hoạch stress test và bảo mật

Bộ bài tự kiểm cho mọi app build theo stack mặc định (Workers, D1, R2, Durable Objects, PWA, có thể có vỏ Android).
Mỗi dự án chép thành `docs/SECURITY_TESTS.md`, điền đường dẫn API thật, đánh dấu cột **Tự động** (đã có trong kịch bản nghiệm thu) hay **Tay**, và giữ mục "Còn hở" ở cuối file. Ví dụ đầy đủ: `docs/SECURITY_TESTS.md` của dự án Love Language.

> **Viết trước khi build.** Bộ test này dựng ở pha kiến trúc, dựa trên brief và kiến trúc, TRƯỚC khi viết dòng code đầu tiên. Build để vượt qua nó, rồi chạy lại chính nó. Viết test sau khi code xong là gian lận: test sẽ uốn theo cách đã code và bỏ qua đúng những lỗ đã tạo.

Quy ước: thử trên local trước; cần 3 tài khoản thử (A và B cùng nhóm, C ở ngoài); không chạy bài tải nặng vào môi trường thật giờ cao điểm; không dùng dữ liệu khách thật.

## Mục lục
1. Đăng nhập và phiên
2. Quyền truy cập dữ liệu người khác
3. Đầu vào và chèn mã
4. Tải tệp
5. Realtime
6. Giới hạn tần suất và chi phí
7. Header và cấu hình
8. Bí mật và thư viện
9. App Android
10. Quyền riêng tư
11. Chịu tải
12. Cổng bảo mật trước phát hành

## 1. Đăng nhập và phiên

- Link đăng nhập email: dùng hai lần, hết hạn, đoán mã, trình quét link của hộp thư (GET không được đốt mã).
- Spam gửi thư: cùng email nhiều lần và **nhiều email khác nhau từ một máy**. Phải có giới hạn theo IP hoặc Turnstile, không thì hết hạn mức gửi thư.
- Chuyển hướng mở: `return=https://evil.com`, `//evil.com`, `/\evil.com`.
- OAuth: sai `state`, thiếu cookie, người dùng hủy, gộp tài khoản theo email đã xác thực.
- Mã trao tay cho app: dùng lại, hết hạn, ký tự lạ, app giả đăng ký cùng scheme.
- Cookie: `HttpOnly`, `Secure`, `SameSite`; đăng xuất thì cookie cũ hết dùng được.
- CSRF: yêu cầu ghi có `Origin` lạ phải bị 403; yêu cầu ghi không phải JSON phải bị 415.

## 2. Quyền truy cập dữ liệu người khác (IDOR)

Dùng tài khoản C gọi vào dữ liệu của A và B, với **mọi** đường API có mã trong URL:
- Đọc, sửa, xóa tài nguyên của nhóm khác.
- Mở kênh realtime của nhóm khác.
- Tải tệp đè lên tệp của người khác; đọc tệp theo đường dẫn đoán.
- Link bí mật (hình nền, chia sẻ): đoán được không (token ≥ 24 byte), đổi link thì link cũ hết hạn ngay.
- Rời nhóm rồi dùng lại phiên cũ.
- Sửa hoặc hoàn tác dữ liệu do người khác tạo.

## 3. Đầu vào và chèn mã

- Tên, ghi chú, tên nhóm chứa `<script>`, `"><svg onload=…>`, emoji, chữ phải sang trái, 10.000 ký tự.
- Kiểm cả nơi hiện ra: giao diện, email, thông báo đẩy, trang tĩnh do server sinh.
- Số: âm, `NaN`, `Infinity`, rất lớn; màu không phải mã màu; mảng quá dài.
- JSON hỏng, sai kiểu, thiếu trường, thêm trường lạ.

## 4. Tải tệp

- Giới hạn loại file theo allowlist; kiểm cả phần mở rộng lẫn magic bytes, không tin `content-type` client khai.
- Ảnh và video: **nén và lưu dạng webp** (ảnh), nén và **giới hạn 20MB** mỗi video.
- Video quá 20MB: không up trực tiếp — nhận **link Facebook / YouTube / TikTok**, nhúng tự play và tắt phụ đề.
- Sai loại (`text/html`, SVG có script đổi đuôi), quá lớn, `content-length` khai gian.
- Đường dẫn `../`, `%2e%2e`, khóa của nhóm khác.
- Phục vụ lại tệp với đúng `content-type` và `nosniff`.
- Dội tải lên liên tục: có chống dội không, có kéo theo thông báo dồn dập không.

## 5. Realtime

- Gói tin quá lớn, dội 1.000 tin trong 10 giây, mở 50 kết nối từ một tài khoản.
- Gửi lại cùng một tin (mạng chập chờn): lưu và phát đúng một lần.
- Dữ liệu lưu tạm (hàng đợi, sự kiện chờ phát lại) có trần số lượng và thời hạn.
- Giao diện bên nhận có trần phần tử hiệu ứng, không treo máy khi bị dội.

## 6. Giới hạn tần suất và chi phí

- Các đường không cần đăng nhập (gửi thư, ghi sự kiện, xem trước lời mời) phải có giới hạn theo IP.
- Ước tính số yêu cầu mỗi người mỗi ngày nhân số người, so với hạn mức miễn phí của Workers, D1, R2, Durable Objects, Resend, FCM.
- Bật cảnh báo chi phí trên dashboard trước khi mở cho người ngoài.

## 7. Header và cấu hình

- App: `Strict-Transport-Security`, `X-Frame-Options: DENY` (hoặc `frame-ancestors`), `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy` chỉ bật quyền cần dùng.
- Content-Security-Policy: thêm khi đã thử với vỏ native (Capacitor chèn script).
- CORS: chỉ cho đúng tên miền trang giới thiệu, không dùng `*` cho API có cookie.
- `sw.js`, `build.json`, `version.json` không cache lâu.

## 8. Bí mật và thư viện

- Quét repo: `git grep -nE "BEGIN (RSA|EC|PRIVATE)|re_[A-Za-z0-9]{20}|AIza|private_key|sk-"`.
- Bí mật chỉ nằm trong secret của nền tảng và GitHub Secrets; tệp `.dev.vars`, khóa ký nằm ngoài git.
- `npm audit --omit=dev` không có mức high, critical. Gói lạ đi qua `kiem-tra-repo`.
- API key công khai theo thiết kế (Firebase `google-services.json`) phải giới hạn theo package hoặc tên miền.

## 9. App Android

- Chỉ Activity chính `exported=true`; service, receiver nội bộ `exported=false`.
- App Links đã xác minh (`pm get-app-links`); link lạ không mở trong khung web của app.
- Hàm native nhận URL (mở trình duyệt, tải cập nhật) chỉ nhận `https://`.
- `allowBackup="false"`; vân tay khóa ký khớp `assetlinks.json`.
- `allowNavigation` chỉ chứa tên miền app; tên miền chứa file tải không nằm trong đó.

## 10. Quyền riêng tư

- Xóa trang, rời nhóm, xóa tài khoản: dữ liệu ở database, kho tệp, phòng realtime, mã thông báo đều bị xóa. Có quy trình trong RUNBOOK.
- Log sự kiện không chứa email, token, mã.
- Link bí mật: người dùng biết cách đổi khi lỡ chia sẻ.

## 11. Chịu tải

Dùng k6 hoặc autocannon, chỉ trên local hoặc giờ thấp điểm:
- Trang tĩnh: 200 người trong 1 phút, phản hồi dưới 300ms.
- API khởi động sau đăng nhập: 50 người liên tục, theo dõi lỗi D1 và giới hạn CPU.
- Realtime: 20 phòng × 2 người viết liên tục 5 phút, độ trễ dưới 300ms.
- Thông báo dồn dập: hai người thao tác liên tục 10 phút, thông báo vẫn cách nhau đúng thời gian chờ.

## 12. Cổng bảo mật trước phát hành

Không phát hành ra người ngoài khi còn một mục chưa qua:
- [ ] Mục 1, 2: không có đường nào đọc hoặc ghi được dữ liệu người khác.
- [ ] Mục 6: đường không cần đăng nhập đã có giới hạn tần suất.
- [ ] Mục 7: đủ header bảo mật.
- [ ] Mục 8: quét bí mật sạch, audit sạch.
- [ ] Mục 9 (nếu có app Android): kiểm manifest và App Links.
- [ ] Danh sách "Còn hở" trong `docs/SECURITY_TESTS.md` đã được Sao đọc và chấp nhận.
