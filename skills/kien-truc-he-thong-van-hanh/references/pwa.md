# Build app bằng PWA để cài về điện thoại

Đọc file này khi hệ thống cần một app trên điện thoại mà không qua App Store hay Google Play. Phần kiến thức ở đây theo nền chuẩn web tại tháng 11/2026. Trước khi build, tra lại các điểm về iOS vì Apple đổi hành vi theo từng bản.

## Mục lục
1. Khi nào chọn PWA
2. Ba thứ bắt buộc
3. Cài trên từng nền tảng
4. Thiết kế cho vận hành
5. Offline và đồng bộ
6. Thông báo đẩy
7. Cập nhật phiên bản
8. Triển khai
9. Checklist nghiệm thu

## 1. Khi nào chọn PWA

PWA là một trang web cài được lên màn hình chính, mở toàn màn hình như app, chạy được khi mạng yếu, và nhận được thông báo đẩy.

| Lựa chọn | Hợp khi | Điểm yếu |
|---|---|---|
| PWA | App nội bộ cho nhân sự, quản lý, đối tác. Cần ra nhanh, một bộ code cho mọi máy, tự cập nhật | Trên iPhone phải cài tay qua Safari, một số tính năng thiết bị bị giới hạn |
| Zalo Mini App | App cho khách hàng cuối ở Việt Nam, cần định danh Zalo và nằm ngay trong Zalo | Phụ thuộc Zalo, có quy trình duyệt |
| Web app nhúng trong Lark | Đội nội bộ đã dùng Lark hằng ngày | Chỉ dùng được trong Lark |
| App native | Cần tính năng thiết bị sâu, hiệu năng cao, hoặc cần hiện diện trên store | Chi phí xây và bảo trì cao, phải qua duyệt store |

Với hệ thống quản trị vận hành, mặc định là PWA cho nội bộ và Zalo cho phía khách. Một bộ code web có thể vừa là PWA vừa nhúng trong Lark.

**Khi Build Brief đòi tính năng hệ điều hành mà PWA không làm được** (đổi hình nền màn khóa, chạy nền khi app tắt, lưu ảnh vào thư viện trên Android), cân nhắc thêm vỏ native Capacitor cho Android tải giao diện từ server: một bộ code web, phần native mỏng. Ghi vào Build Brief các giới hạn đã kiểm thật:
- Không app nào trên iPhone tự đổi được hình nền màn khóa, kể cả app App Store. Chỉ có app Phím tắt cộng Tự động hóa, không tức thì.
- Hiện nội dung tức thì trên màn khóa iPhone cần app iOS gốc (Live Activity) và tài khoản Apple Developer 99 USD mỗi năm.
- Facebook và Google chặn đăng nhập trong khung web của app native: phải đăng nhập qua trình duyệt của máy rồi trao mã về app.
- App Android ngoài Google Play: người dùng phải cho phép cài từ nguồn ngoài, và app phải tự lo cập nhật.
Bài học chi tiết ở `references/bai-hoc-thuc-chien.md` của skill `build-app-van-hanh`.

## 2. Ba thứ bắt buộc

1. **HTTPS.** Mọi tính năng PWA chỉ chạy trên HTTPS.
2. **Web app manifest.** File JSON khai báo app, gắn vào trang bằng thẻ link.
3. **Service worker.** Tập lệnh chạy nền, lo bộ nhớ đệm, offline và thông báo đẩy.

Manifest tối thiểu:

```json
{
  "name": "Tên đầy đủ của app",
  "short_name": "Tên ngắn",
  "start_url": "/?source=pwa",
  "scope": "/",
  "display": "standalone",
  "background_color": "#ffffff",
  "theme_color": "#0b5cff",
  "lang": "vi",
  "icons": [
    { "src": "/icons/192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icons/512.png", "sizes": "512x512", "type": "image/png" },
    { "src": "/icons/512-maskable.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ]
}
```

Thêm cho iOS trong phần head: thẻ `apple-touch-icon` cỡ 180, thẻ `meta name="theme-color"`, và `viewport-fit=cover` kèm padding theo `env(safe-area-inset-*)` để không bị che bởi tai thỏ và thanh điều hướng.

`short_name` nên dưới 12 ký tự để không bị cắt dưới icon. Icon maskable phải có vùng an toàn ở giữa vì Android cắt theo hình dạng riêng.

## 3. Cài trên từng nền tảng

| Nền tảng | Cách cài | Lưu ý |
|---|---|---|
| Android, Chrome | Trình duyệt tự gợi ý cài, hoặc app tự hiện nút cài bằng cách bắt sự kiện `beforeinstallprompt` | Sự kiện này không có trên Safari |
| iPhone, iPad | Mở bằng Safari, bấm Chia sẻ, chọn Thêm vào Màn hình chính | Không có gợi ý tự động. Phải có màn hình hướng dẫn |
| Máy tính, Chrome và Edge | Nút cài trên thanh địa chỉ | Hợp cho quản lý dùng trên máy bàn |

Bẫy lớn nhất ở Việt Nam: người dùng mở link từ Zalo hoặc Facebook, link mở trong trình duyệt nhúng của các app này và không cài được. App phải tự nhận ra đang ở trong trình duyệt nhúng và hiện hướng dẫn mở bằng Safari hoặc Chrome.

Luồng cài nên thiết kế:

1. Lần đầu mở, app nhận diện nền tảng và trình duyệt.
2. Trong trình duyệt nhúng: hiện hướng dẫn mở bằng trình duyệt chính.
3. Trên Android: hiện nút Cài app của riêng mình, bấm thì gọi gợi ý cài.
4. Trên iPhone: hiện hình minh họa hai bước Chia sẻ rồi Thêm vào Màn hình chính.
5. Đã cài rồi, nhận biết qua `display-mode: standalone`, thì ẩn hướng dẫn.
6. Gửi kèm QR và một trang hướng dẫn ngắn khi triển khai cho nhân sự.

Ghi sự kiện đã cài và nền tảng vào log để biết tỷ lệ nhân sự đã cài.

## 4. Thiết kế cho vận hành

- Thiết kế cho một tay và ngón cái. Hành động chính nằm ở nửa dưới màn hình, vùng chạm tối thiểu 44 điểm.
- Màn hình đầu tiên là việc cần làm của vai đó, không phải menu.
- Mỗi màn hình một việc. Nhập liệu ít trường, chọn thay cho gõ, điền sẵn giá trị hay gặp.
- Dùng camera cho ảnh xác nhận và quét mã, dùng định vị cho check-in khi có lý do vận hành và có sự đồng ý của người dùng.
- Đăng nhập một lần và giữ phiên dài. Ưu tiên đăng nhập qua Zalo, Google hoặc mã gửi về điện thoại.
- Phản hồi tức thì khi bấm. Việc cần mạng thì hiện trạng thái đang gửi, đã gửi, gửi lỗi.
- Tùy chọn hiển thị lưu theo tài khoản ở server, đổi máy không mất.
- Mọi thao tác có nghĩa phát một sự kiện về hub theo từ điển sự kiện.

## 5. Offline và đồng bộ

Chọn mức offline theo tình huống vận hành, không làm quá mức cần:

| Mức | Hành vi | Dùng cho |
|---|---|---|
| 1. Vỏ app | App mở được khi mất mạng, báo đang offline | Mọi PWA |
| 2. Đọc offline | Xem được dữ liệu đã tải gần nhất | Danh sách việc, lịch, thông tin khách |
| 3. Ghi offline | Thao tác được lưu hàng đợi, có mạng thì gửi | Kho, giao hàng, hiện trường nơi sóng yếu |

Kỹ thuật:

- Service worker cất vỏ app vào Cache Storage theo chiến lược ưu tiên bộ nhớ đệm, và gọi API theo chiến lược ưu tiên mạng rồi lùi về bản đã cất.
- Dữ liệu có cấu trúc lưu ở IndexedDB.
- Ghi offline: mỗi thao tác tạo một bản ghi trong hàng đợi kèm mã duy nhất do máy sinh. Khi có mạng, gửi tuần tự. Server dùng mã đó để chống ghi trùng.
- Background Sync không có trên iOS. Phải tự gửi lại hàng đợi khi app được mở và khi có sự kiện có mạng trở lại.
- Quy tắc xung đột phải định trước: bản ghi bị sửa ở hai nơi thì bên nào thắng, và người dùng được báo thế nào.
- Hiện rõ số thao tác đang chờ gửi. Người ở hiện trường cần biết việc của mình đã về hệ thống chưa.
- Trình duyệt có thể xóa dữ liệu lưu cục bộ khi máy thiếu chỗ. Trên iPhone, dữ liệu còn có thể bị xóa khi app lâu không được mở, mốc hay được nhắc là 7 ngày, và khi người dùng xóa lịch sử Safari. Dung lượng lưu trên iPhone cũng hẹp hơn Android. Dữ liệu chưa đồng bộ là dữ liệu có rủi ro, nên đồng bộ sớm nhất có thể và không coi bộ nhớ của máy là nơi lưu lâu dài.
- Trên iPhone không có Background Sync, Periodic Background Sync và Background Fetch. Quyền định vị có thể bị hỏi lại theo từng phiên. `100vh` gây nhảy bố cục trên Safari, dùng `100dvh`.

## 6. Thông báo đẩy

- Dùng Web Push qua service worker với cặp khóa VAPID. Server giữ danh sách đăng ký nhận của từng thiết bị theo tài khoản.
- Android: chạy trên trình duyệt và trên app đã cài.
- iPhone: chỉ chạy khi app đã được thêm vào màn hình chính, từ iOS 16.4 trở lên, và chỉ xin quyền được sau một thao tác bấm của người dùng.
- Xin quyền đúng lúc: sau khi người dùng vừa thấy giá trị, kèm một câu giải thích sẽ nhận gì. Bị từ chối một lần thì rất khó xin lại.
- Đăng ký nhận có thể hết hạn. Server xóa đăng ký khi gửi bị báo không còn hiệu lực, và app đăng ký lại khi mở.
- Thông báo đẩy của PWA kém tin cậy hơn tin nhắn Zalo hay Lark. Với cảnh báo quan trọng, gửi song song qua kênh chat. PWA là nơi thao tác, chat là nơi gọi người ta quay lại.

## 7. Cập nhật phiên bản

- Service worker mới chỉ có hiệu lực khi các tab cũ đóng. Người dùng ít khi đóng app, nên phải chủ động: phát hiện bản mới, hiện thanh Có bản cập nhật, bấm thì kích hoạt bản mới và tải lại.
- Đặt tên bộ nhớ đệm theo phiên bản, xóa bộ cũ khi bản mới kích hoạt.
- File `sw.js` và manifest không được cache dài ở tầng CDN, nếu không người dùng kẹt ở bản cũ.
- API có phiên bản. App cũ gọi API mới phải nhận được thông điệp yêu cầu cập nhật, không phải lỗi khó hiểu.
- Hiện số phiên bản trong trang cài đặt của app để hỗ trợ khi có lỗi.
- Không trông vào service worker để iPhone nhận bản mới: mỗi bản build sinh `/build.json` (không cache), app kiểm khi mở lại và mỗi 10 phút, có bản mới thì tự tải lại lúc người dùng rảnh tay.
- Có vỏ native: `version.json` công khai (mã, tên, ngày, link), app tự tải và mở màn hình cài. Tên miền chứa file tải không được nằm trong danh sách mở trong app (`allowNavigation`), không thì bấm tải không có gì xảy ra.
- Nghiệm thu cập nhật từ **bản cũ nhất còn ngoài kia**, không chỉ từ bản ngay trước.

## 8. Triển khai

- Cloudflare Pages hoặc Workers phục vụ phần tĩnh và API trên cùng tên miền, có sẵn HTTPS. Khớp với nền hub trong `hub-du-lieu.md`.
- Dùng tên miền riêng của doanh nghiệp. Đổi tên miền sau khi người dùng đã cài là phải cài lại.
- Công cụ: Vite kèm plugin PWA và Workbox lo phần service worker và manifest, không cần viết tay từ đầu.
- Kiểm bằng Lighthouse trong Chrome DevTools và tab Application.
- Muốn có mặt trên Google Play về sau, đóng gói PWA bằng Trusted Web Activity. App Store của Apple không nhận PWA trần.

Khi build, phần code giao cho skill build app. File này cung cấp yêu cầu và các bẫy để đưa vào Build Brief.

## 9. Checklist nghiệm thu

- Cài được trên một máy Android và một iPhone thật, icon và tên hiển thị đúng.
- Mở từ Zalo thì có hướng dẫn chuyển sang trình duyệt chính.
- Mở toàn màn hình, không bị tai thỏ và thanh hệ thống che nội dung.
- Bật chế độ máy bay vẫn mở được app và thấy thông báo offline.
- Nếu có ghi offline: thao tác khi mất mạng, bật mạng lại thì dữ liệu về server đúng một lần.
- Thông báo đẩy tới được trên cả hai nền tảng sau khi cài.
- Phát hành bản mới thì máy đã cài nhận được trong một lần mở app, kể cả máy đang chạy bản cũ nhất.
- Đăng nhập giữ được qua các lần mở.
- Mỗi thao tác chính ghi sự kiện về hub.
- Điểm Lighthouse phần PWA và hiệu năng đạt mức chấp nhận trên máy tầm trung.
