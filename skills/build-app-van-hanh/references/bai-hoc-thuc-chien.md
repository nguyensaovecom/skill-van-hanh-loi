# Bài học thực chiến

Đúc kết từ các dự án đã build cùng Sao. Dự án đầu tiên là Love Language, tháng 11/2026: PWA viết tay realtime trên Cloudflare, có app Android bọc bằng Capacitor và hình nền màn khóa.
Mỗi bài có ba phần: **hiện tượng** (Sao thấy gì), **gốc** (vì sao), **luật** (lần sau làm gì ngay từ đầu).
Đọc file này khi bắt đầu dự án mới, trước khi viết Build Brief kỹ thuật, và trước mỗi lần phát hành.

## Mục lục
1. Quy tắc chung rút ra
2. Cập nhật app và phát hành
3. App Android bọc web (Capacitor)
4. iPhone và PWA
5. Cử chỉ chạm và vẽ
6. Hiệu năng trên điện thoại
7. Đăng nhập
8. Realtime và thông báo
9. Cloudflare và môi trường Windows
10. Quy trình làm việc với Sao

---

## 1. Quy tắc chung rút ra

1. **Cơ chế cập nhật phải có từ bản đầu tiên giao cho người dùng.** Bản đầu thiếu đường cập nhật thì mọi bản sửa sau đều kẹt ở máy người dùng. Xem mục 2.
2. **Đọc dữ liệu trước khi đoán.** Hai lỗi khó nhất ("lưu ảnh không được", "bấm Cập nhật không tải") đều tìm ra gốc trong vài phút nhờ bảng `event_log`. Mọi đường lỗi phải ghi sự kiện kèm **lý do** (`*.failed` với `reason`). Không ghi lý do thì chỉ còn đoán.
3. **Không báo thành công khi chưa chắc.** Bản đầu lưu ảnh rơi vào đường "tải file của web", vốn không chạy trong app Android, nhưng vẫn báo "Đã tải ảnh về máy". Nhánh dự phòng phải kiểm được kết quả, không thì báo thất bại rõ ràng.
4. **Thử trên máy thật trước khi nói xong.** Trình duyệt máy tính không lộ được: thao tác giữ lâu của Android, cú click giả sau nhấn đúp, tốc độ nén ảnh, khung web không tải file. Kết thúc mỗi đợt bằng bảng "đã thử ở đâu, chưa thử ở đâu".
5. **Số đo trước, sửa sau.** "Chụp chậm" thì đo từng bước: vẽ 34ms, nén JPEG 1.500ms. Sửa đúng bước nén. Không đo thì dễ sửa nhầm chỗ.
6. **Tính năng không được phụ thuộc vào trạng thái "đã sẵn sàng".** Hình nền màn khóa từng chỉ có khi đã kết nối và đã viết, nên người dùng mới (đang chờ người kia nhận lời) bấm Đặt hình nền chỉ nhận lỗi. Mọi tính năng phải chạy được ở trạng thái rỗng: tài khoản mới, chưa kết nối, trang trống. Tài nguyên luôn có đường lùi (ảnh riêng → ảnh mặc định), và thử bằng một tài khoản mới tinh trước khi giao.
7. **Phần chạy trên điện thoại được thì để điện thoại làm.** Worker gói miễn phí có 10ms CPU: vẽ ảnh 1179×2556 trên server không nổi, chuyển sang máy người viết vẽ rồi tải lên.

## 2. Cập nhật app và phát hành

| Hiện tượng | Gốc | Luật |
|---|---|---|
| Bấm "Cập nhật" 26 lần, không tải gì | `allowNavigation` của Capacitor có tên miền chứa file APK, nên link mở ngay trong khung web của app. Khung web không có DownloadListener nên không tải gì | Tên miền chứa file tải **không bao giờ** nằm trong `allowNavigation`. Khung web luôn có `setDownloadListener`. App có hàm native tự tải bằng DownloadManager rồi mở màn hình cài |
| Đã bấm cập nhật nhưng máy vẫn chạy bản cũ | Người dùng không biết phải mở file vừa tải và bấm Cập nhật | App tự mở màn hình cài khi tải xong. Hướng dẫn trong app ghi đúng 3 bước, có nút Chép link dự phòng |
| Trình duyệt lấy lại file APK cũ | Bộ nhớ đệm | Link tải kèm `?v=<mã phiên bản>`; header `Cache-Control: no-cache` cho APK và `version.json` |
| iPhone vẫn chạy giao diện cũ | PWA trên iPhone ít khi tự kiểm bản service worker mới, và app treo nền không tải lại | Mỗi bản build sinh `/build.json` (`no-store`). App kiểm khi mở lại và định kỳ, có bản mới thì tự tải lại lúc người dùng rảnh tay |
| Bản app cũ không có hàm native mới | Phần web cập nhật từ xa, phần native thì không | Web luôn kiểm hàm có tồn tại không (`typeof p.fn === "function"`), lỗi "is not a function" coi là **bản cũ**, chuyển sang hướng dẫn cập nhật thay vì báo lỗi chung |

**Thiết kế chuẩn cho app có vỏ native:**
- `version.json` công khai: `versionCode`, `versionName`, `date`, `url`, `externalUrl` (link tải mở được bằng trình duyệt từ app cũ), `notes`. Trang giới thiệu hiện "Bản mới nhất X · cập nhật ngày …" từ chính file này.
- Lệnh phát hành một bước: lấy bản build CI, ghi `version.json`, deploy. Mã phiên bản tăng theo lượt build CI, tên phiên bản lấy từ tệp VERSION.
- Cổng phát hành có mục "cài đè bản mới lên bản cũ trên máy thật". Xem `kiem-thu-ux-ui.md`.

## 3. App Android bọc web (Capacitor)

- **Giao diện tải từ server (`server.url`)**: sửa web là mọi máy nhận ngay, chỉ đổi phần native mới cần APK mới. Nói rõ điều này với Sao để Sao biết khi nào phải phát hành APK.
- **Khóa ký**: tạo một lần, sao lưu ngoài máy, nạp vào GitHub Secrets. Mất khóa thì người dùng phải gỡ app cài lại, và phải đổi vân tay trong `assetlinks.json`.
- **Giữ ngón tay lâu trên khung web Android** làm máy hủy thao tác chạm (`pointercancel`) vì tưởng là chọn chữ. Tắt ở native: `setLongClickable(false)`, `setOnLongClickListener(v -> true)`, `setHapticFeedbackEnabled(false)`; CSS `user-select:none`, `-webkit-touch-callout:none`.
- **Lưu ảnh**: khung web không tải file, `<a download>` và Web Share không chạy. Lưu bằng MediaStore qua plugin native vào `Pictures/<Tên app>`.
- **Đăng nhập Facebook/Google trong khung web bị chặn.** Mở trình duyệt của máy, xong thì server tạo mã một lần (5 phút, lưu SHA-256), quay về app bằng `intent://…;scheme=<app>;package=<id>;end`, app đổi mã lấy phiên. Không cần đổi cấu hình OAuth.
- **App Links** cho link email và link mời: `assetlinks.json` với vân tay SHA-256 của khóa ký.
- **FCM**: tin dữ liệu ưu tiên cao (`priority: high`). Máy Xiaomi, Oppo, Vivo, Samsung cần hướng dẫn tắt tối ưu pin.
- `allowBackup="false"` để cookie phiên không vào bản sao lưu.
- Bất cứ hàm native nào phần web gọi đều phải có đường lùi khi bản app cũ chưa có hàm đó.

## 4. iPhone và PWA

- **Apple không cho app nào tự đổi hình nền màn khóa**, kể cả app App Store. Đường duy nhất là app Phím tắt (tác vụ Đặt hình nền) cộng Tự động hóa. Phím tắt có thể bị người dùng xóa: hướng dẫn tải lại từ App Store (app miễn phí của Apple).
- Dễ cài nhất: tự tạo một phím tắt mẫu có "câu hỏi khi nhập", chia sẻ link iCloud; app chép sẵn dữ liệu riêng rồi mở link. Tự động hóa không chia sẻ được, mỗi người tự tạo.
- Muốn hiện tức thì trên màn khóa iPhone: cần app iOS gốc (Live Activity) và tài khoản Apple Developer 99 USD mỗi năm. Ghi vào Build Brief như một giới hạn, đừng hứa.
- Lưu ảnh trên iPhone: dùng `navigator.share({files})`, người dùng chọn "Lưu hình ảnh". `<a download>` không chạy trong PWA.
- Thông báo đẩy chỉ chạy khi đã thêm vào màn hình chính, iOS 16.4 trở lên, xin quyền sau một thao tác bấm.

## 5. Cử chỉ chạm và vẽ

| Hiện tượng | Gốc | Luật |
|---|---|---|
| Nút ẩn ở mép màn hình khó bấm, giữ mép lẫn với giữ để tẩy | Vùng chạm 24px quá hẹp, hai cử chỉ cùng kiểu "giữ" | Vùng chạm tối thiểu 44px. Không cho hai tính năng dùng chung một kiểu cử chỉ. Đổi sang nhấn đúp chia hai nửa màn hình |
| Nhấn đúp xong, dãy cảm xúc hiện rồi mất ngay, hoặc chọn nhầm | Sau `pointerup`, điện thoại bắn thêm một "click giả" vào đúng chỗ ngón tay, trúng lớp vừa hiện | Chặn tại nguồn: `touchend` → `preventDefault()` ngay sau nhấn đúp. Lớp mới hiện không nhận chạm trong khoảng 380ms đầu (kể cả lớp nền để đóng). Hiện menu lệch khỏi ngón tay |
| Nhấn đúp để lại hai chấm mực | Lần chạm đầu đã ghi thành nét | Chấm của lần chạm đầu chờ 320ms rồi mới ghi; nếu là nhấn đúp thì bỏ cả hai. Chưa gửi nét cho người khác khi còn có thể là một cú chạm |
| Giữ để tẩy không ăn, để lại chấm | Ngón rung quá ngưỡng 8px; ngưỡng thời gian 450ms dài hơn ngưỡng giữ của Android | Ngưỡng xê dịch 14px, thời gian 330ms. Không vẽ chấm khi ngón còn giữ yên. Có thêm **nút chuyển chế độ Tẩy** để không phụ thuộc cử chỉ giữ |
| Co giãn cỡ tẩy không nhạy | Cùng tỉ lệ với bút, nhưng tẩy cần dải cỡ rộng hơn | Tẩy đổi cỡ theo lũy thừa 1,8 của độ mở hai ngón |

Luật cử chỉ (ngưỡng thời gian, khoảng cách, chia vùng) nằm trong `packages/domain` và có test, không rải trong giao diện.

## 6. Hiệu năng trên điện thoại

- `canvas.toBlob` 1080×1920 mất 1 đến 2,5 giây trên máy tầm trung (PNG còn chậm hơn JPEG ở máy yếu). **Hiện canvas ngay, mã hóa sau**, chỉ chờ khi người dùng bấm Lưu.
- Việc nặng (vẽ hình nền, nén ảnh) **đợi tay rảnh**: kiểm "đang chạm hoặc vừa nhấc tay dưới 800ms" rồi mới chạy, không thì nét vẽ giật.
- Ảnh nền tải một lần rồi giữ trong bộ nhớ (cache theo key).
- Giữ hiệu ứng (mưa icon) có trần số phần tử (60) để máy yếu không treo khi bị dội.
- Trình duyệt thử nghiệm bị ẩn hoặc nằm sau cửa sổ khác thì timer bị bóp (60ms thành 300ms trở lên): kết quả đo thời gian lúc đó không tin được, test cử chỉ phải bắn sự kiện liền nhau.

## 7. Đăng nhập

- Link email: GET chỉ trả trang tự gửi POST, để trình quét link của hộp thư không đốt mã. Trang đó dùng `referrer-policy: same-origin`; nếu để `no-referrer` thì Origin thành `null` và bị chặn chống giả mạo.
- Gửi lại thư: giới hạn theo email **và theo IP** (Turnstile hoặc rate limit). Chỉ giới hạn theo email thì vẫn bị spam bằng nhiều email khác nhau.
- Facebook Login cần app Meta ở chế độ Live, URL chính sách riêng tư, URL xóa dữ liệu; không cần xác minh doanh nghiệp cho quyền `email`, `public_profile`.
- Phiên lưu SHA-256 của token, cookie `HttpOnly`, `Secure`, `SameSite=Lax`.

## 8. Realtime và thông báo

- Durable Object có WebSocket Hibernation: trạng thái mỗi socket để trong attachment, gồm cả "đang nhìn màn hình" (`visible`).
- **"Đã xem"** = có socket đang nhìn màn hình lúc có nét mới, hoặc khi mở lại app. Hiện cho người viết: "đang xem", "đã xem lúc hh:mm", "chưa xem".
- **Thông báo chỉ khi người kia chưa xem**, sau một khoảng ngừng (5 giây), có thời gian chờ giữa hai lần báo.
- Việc cần nhanh (đổi hình nền) **không đợi mốc thông báo**: tải ảnh lên xong thì báo ngay một tin im lặng, chống dội tối đa 1 lần mỗi 2 giây.
- Sự kiện gửi lúc người kia vắng mặt (cảm xúc) lưu lại có hạn (3 ngày, tối đa 5 lượt) và phát lại khi họ mở app, đánh dấu đã xem để không phát hai lần.
- Gửi lại nét khi mạng chập chờn: kiểm tồn tại bằng SELECT trước, đừng dựa vào `rowsWritten` của `INSERT OR IGNORE`.

## 9. Cloudflare và môi trường Windows

- Trang tĩnh nay là Worker có static assets (thay Pages). File `.html` bị chuyển hướng 307 sang đường dẫn không đuôi.
- `wrangler dev` không nạp lại thư mục build: build xong phải khởi động lại. Tiến trình `workerd` cũ có thể vẫn giữ cổng sau khi dừng lệnh, làm trang trả file cũ: kiểm tiến trình giữ cổng, dừng hết `workerd` trước khi chạy lại.
- Có custom domain thì chạy local phải thêm `--local-upstream 127.0.0.1:<cổng>`.
- D1 local báo "internal error" vì đường dẫn Windows quá dài: `--persist-to` tới thư mục tạm ngắn.
- Bật R2 trên dashboard trước khi deploy binding R2 (lỗi 10042).
- `wrangler secret put` từ thư mục khác cần `--name <worker>`.
- Git Bash: heredoc dài dễ lỗi cú pháp, viết file bằng công cụ ghi file. `openssl -subj` cần `MSYS_NO_PATHCONV=1`. Repo có đường dẫn dài cần `git config core.longpaths true`.
- `vite build` thỉnh thoảng lỗi ngẫu nhiên trên Windows: chạy lại một lần trước khi đi tìm lỗi.
- Thêm tên miền con mới (DNS) là thay đổi hạ tầng thật: hỏi Sao trước.

## 10. Quy trình làm việc với Sao

- Sao báo lỗi theo cảm nhận ("chậm", "không lưu được"). Việc đầu tiên: đọc log, đo, tái hiện. Báo lại gốc lỗi bằng một câu dễ hiểu kèm bằng chứng (số lần bấm, lý do ghi trong log).
- Mỗi đợt sửa kết thúc bằng: link đã triển khai, cần Sao làm gì trên máy (từng bước), cái gì chưa thử trên máy thật.
- Việc cần Sao tự làm (bí mật, khóa ký, cấu hình Meta, phím tắt iPhone) viết thành từng bước bấm, kèm ảnh màn hình nếu có thể.
- Giữ một file danh sách stress test bảo mật trong repo, đánh dấu bài nào đã tự động, bài nào còn hở, và việc cần làm theo thứ tự ưu tiên.
