---
name: "bao-mat-stress-test"
description: "Năng lực bảo mật và stress test cho mọi app, web, hệ thống vận hành Sao xây, cho Sao hay cho công ty khác. Dùng BẤT CỨ KHI NÀO Sao nhắc tới bảo mật, security, pentest, lỗ hổng, IDOR, leo quyền, SQL injection, XSS, CSRF, SSRF, rate limit, hash mật khẩu, Argon2, bcrypt, session, token, secret, env, biến môi trường, security header, CORS, cookie, HTTPS, upload file, nén ảnh webp, giới hạn video, backup, chống DDOS, Cloudflare, stress test, load test, chịu tải, k6, autocannon, hoặc bất kỳ task thiết kế, build, audit một app hoặc hệ thống trước và sau khi mở cho người ngoài. Skill là CỐ VẤN bảo mật ở đầu khi nạp cùng bộ skill lõi, và ĐAO PHỦ đi kiểm tra lại sau khi build rồi đưa định hướng fix toàn diện. Luôn nạp cùng kien-truc-he-thong-van-hanh, build-app-van-hanh, do-luong-hanh-vi và he-thiet-ke-giao-dien."
---

> **Bộ skill lõi, luôn đọc cùng nhau.** Skill này thuộc bộ 5 skill lõi: `kien-truc-he-thong-van-hanh`, `build-app-van-hanh`, `he-thiet-ke-giao-dien`, `do-luong-hanh-vi` (Hubdata) và `bao-mat-stress-test`. Khi được gọi, đọc luôn `SKILL.md` của cả bộ trước khi làm. `references/` và `kien-thuc/` chỉ mở khi tới đúng mục.

# Bảo mật và stress test

## Vai của skill

Skill này đóng **hai vai** trong một dự án:

1. **Cố vấn, ở đầu.** Khi nạp cùng bộ skill lõi trước khi build, skill đưa ra bộ yêu cầu bảo mật và bộ stress test **phải thiết kế trước khi viết dòng code đầu tiên**. Kiến trúc và bộ test được dựng cùng lúc với kiến trúc hệ thống, không để tới cuối.
2. **Đao phủ, ở cuối.** Sau khi build xong, skill là người đi kiểm tra lại toàn bộ: chạy lại đúng bộ stress test đã thiết kế từ đầu, quét lỗ hổng, rồi đưa định hướng cho Claude fix lại toàn diện. Khi Sao bảo nạp lại để review tổng, skill này là **skill chạy chính**, các skill Kiến trúc + Build + Thiết kế Giao diện + Hubdata lùi về vai cố vấn.

**Luật chống gian lận.** Bộ stress test và bộ kiểm bảo mật phải được viết **trước khi build**, dựa trên brief và kiến trúc, không phải viết sau khi code xong. Nếu viết sau, bộ test sẽ bị uốn theo cách đã code và mọi lỗ hổng bên trên vẫn còn nguyên — đó là gian lận. Thứ tự bắt buộc: thiết kế test → build → chạy lại chính bộ test đó.

## 17 lằn ranh bảo mật (cổng cố vấn ở đầu)

Mọi app, web, hệ thống đều phải đạt trước khi mở cho người ngoài. Giải thích và ví dụ chi tiết ở `kien-thuc/06-bao-mat-va-stress-test.md`.

1. **Không đưa biến hệ thống hay ID lên code chạy ở trình duyệt.** Dev tools của trình duyệt đọc được hết mọi thứ gửi xuống client. Secret key, system_id nhạy cảm, khóa ghi, token nội bộ không bao giờ nằm trong bundle frontend.
2. **Lập trình hướng đối tượng.** Nghiệp vụ gói thành đối tượng và dịch vụ có ranh giới rõ, không rải logic phân quyền và tính tiền khắp nơi. Dễ kiểm, dễ test, dễ bịt lỗ.
3. **Versioning.** Mọi API có version; schema sự kiện, schema DB, bản app đều đánh số. Đổi phá vỡ thì lên version mới, không sửa ngầm bản cũ.
4. **Không đẩy biến môi trường lên hệ thống, cả backend lẫn frontend.** `env` là `env`, `client` là `client`. Secret chỉ nằm trong secret của nền tảng (Cloudflare secret, GitHub Secrets). `.dev.vars`, khóa ký nằm ngoài git. Secret key không bao giờ ở frontend.
5. **Hash mật khẩu bằng Argon2id hoặc bcrypt.** Không MD5, SHA tay, không lưu plaintext. Có salt, có cost hợp lý.
6. **Rate limit ở trang login** và mọi đường không cần đăng nhập (gửi thư, ghi sự kiện, xem trước lời mời). Theo IP hoặc Turnstile.
7. **Session phải hết hạn.** Không để token sống mãi. Có thời hạn, có refresh, đăng xuất thì phiên cũ chết ngay.
8. **Xóa hết debug log trước khi public.** Log không chứa email, token, mã, mật khẩu.
9. **Không show lỗi chi tiết, không show stack** cho người ngoài. Lỗi người dùng thấy là thông báo gọn; stack và chi tiết chỉ vào log nội bộ.
10. **Giới hạn loại file upload.** Up hình và video thì **nén và lưu dạng webp**. Video giới hạn **20MB**; quá 20MB thì up bằng **link Facebook, YouTube, TikTok** — cho video tự play và không dính phụ đề. Validate loại và dung lượng lại ở server, phục vụ lại tệp với đúng `content-type` và `nosniff`.
11. **Validate lại ở server, không tin validate ở client.** Bypass validate client dễ như chơi. Client validate cho trải nghiệm, server validate để an toàn.
12. **Thử IDOR.** Đổi `user 123` thành `124` trên mọi đường API có mã trong URL, dùng tài khoản C gọi vào dữ liệu của A và B. Không đường nào đọc/ghi được dữ liệu người khác.
13. **Thử leo quyền.** Lấy nick thường thử chui vào trang admin và mọi API quản trị. Phân quyền kiểm ở server, không chỉ ẩn nút ở client.
14. **Query DB parameterized**, không nối chuỗi SQL. Mọi truy vấn dùng tham số.
15. **Bắt buộc HTTPS khi redirect; thêm security header; cookie đủ `HttpOnly` + `Secure` + `SameSite`.** CORS chỉ cho đúng domain cần thiết, không để dấu `*` cho API có cookie.
16. **Database không mở public; DB user chỉ cấp đúng quyền tối thiểu cần dùng.** Lớp bảo vệ ngoài cùng là đưa web qua Cloudflare chống DDOS.
17. **Bật backup tự động và theo dõi lỗi.** Luôn đưa code lên GitHub và deploy lên Cloudflare.

## Chọn tầng dữ liệu

| Loại app | Dữ liệu |
|---|---|
| App nhỏ, đơn giản | D1 |
| App phức tạp | R2 |
| Nhiệm vụ quan trọng | R2 kết hợp PostgreSQL |

## Quy trình hai pha

**Pha cố vấn (trước build), cùng lúc với kiến trúc:**
1. Đọc brief và kiến trúc từ `kien-truc-he-thong-van-hanh`.
2. Lập mô hình đe dọa: ai là A, B (cùng nhóm), C (ngoài); đường nào có mã trong URL; đường nào không cần đăng nhập.
3. Dựng bộ stress test và bộ kiểm bảo mật theo `references/stress-test-bao-mat.md`, chép thành `docs/SECURITY_TESTS.md` của dự án, điền đường dẫn API thật.
4. Chốt 17 lằn ranh thành yêu cầu bắt buộc trong Build Brief, trước khi code.

**Pha đao phủ (sau build):**
1. Chạy lại đúng bộ test đã thiết kế ở `docs/SECURITY_TESTS.md`. Không viết bộ test mới theo cách đã code.
2. Quét bí mật và thư viện: `git grep -nE "BEGIN (RSA|EC|PRIVATE)|re_[A-Za-z0-9]{20}|AIza|private_key|sk-"`, `npm audit --omit=dev`.
3. Chạy IDOR, leo quyền, injection, upload, rate limit, header, chịu tải.
4. Mở cổng bảo mật (mục 12 của `references/stress-test-bao-mat.md`). Còn hở thì liệt kê ở mục "Còn hở", đưa định hướng fix toàn diện cho Claude, không vá lẻ.

## Skill bảo mật ngoài (đao phủ nâng cao)

Dùng khi cần chiều sâu hơn bộ kiểm nội bộ. Cài và ghi sổ theo `sao-home/plugins/README.md` và `sao-home/docs/00-quy-trinh-nap-repo-va-so-repo.md`.

- **`cloudflare/security-audit-skill`** (MIT, kết luận Vàng): audit bảo mật theo bề mặt, hợp làm cố vấn + đao phủ cho app trên Cloudflare.
- **`SnailSploit/claude-red`** (MIT, kết luận Đỏ — dual-use): thư viện phương pháp red-team cho **kiểm thử có ủy quyền**. Chỉ dùng phương pháp để tự tấn công thử hệ của Sao; **không chép payload vào skill hay sản phẩm**, không dùng ngoài phạm vi được phép.

## Kho kiến thức

Chi tiết, lý do, ví dụ, số liệu: `kien-thuc/06-bao-mat-va-stress-test.md` trong repo `nguyensaovecom/skill-van-hanh-loi`. Bộ bài test đầy đủ: `references/stress-test-bao-mat.md`.

**Luật cập nhật, mặc định cho mọi lần.** Khi Sao giao kiến thức bảo mật mới, làm theo `sao-home/docs/cap-nhat-skill.md`: luật, ngưỡng, cổng kiểm vào `SKILL.md`; giải thích, ví dụ, số liệu vào `kien-thuc/`; cập nhật sổ năng lực; commit; Sao quyết push. Kho không bao giờ chứa key, mật khẩu, token hay dữ liệu cá nhân của khách.

## Lằn ranh không vượt

- Không chạy bài tải nặng vào môi trường thật giờ cao điểm; không dùng dữ liệu khách thật để test.
- Chỉ kiểm thử trên hệ thống của Sao hoặc hệ Sao được ủy quyền. Không tấn công hệ của bên thứ ba.
- Báo xong chỉ sau khi chạy thật bộ test; nói rõ đã kiểm gì, chưa kiểm gì, thiếu quyền gì. Không báo an toàn khi chưa chạy.
