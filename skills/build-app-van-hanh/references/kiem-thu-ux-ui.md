# Kế hoạch kiểm thử UX và UI

Dùng cho mọi app có người dùng thật, nhất là app trên điện thoại. Mục tiêu: lỗi Sao gặp trên máy thật phải được bắt trước khi giao.
Chép phần cần dùng vào `docs/TEST_PLAN.md` của dự án, đánh dấu từng mục khi qua. Kết quả mỗi đợt ghi vào CHANGELOG: đã thử ở đâu, chưa thử ở đâu.

## Mục lục
1. Ma trận thiết bị
2. Ba tầng kiểm
3. Kiểm từng màn hình
4. Cử chỉ và chạm
5. Ngân sách thời gian phản hồi
6. Trạng thái và thông báo lỗi
7. Mạng, nền, mở lại
8. Cập nhật và cài đặt
9. Trợ năng và chữ
10. Cách tự động hóa
11. Mẫu biên bản kiểm trên máy thật

## 1. Ma trận thiết bị

Tối thiểu trước khi nói "xong":

| Máy | Vì sao |
|---|---|
| Android tầm trung (Samsung A, Xiaomi Redmi) | Nhiều người dùng nhất, máy yếu lộ lỗi chậm |
| Android cao cấp hãng Samsung | Giao diện One UI, Bộ sưu tập, tối ưu pin riêng |
| Một máy Xiaomi, Oppo hoặc Vivo | Tối ưu pin chặn thông báo và chạy nền |
| iPhone đời gần (iOS mới nhất) | Safari, PWA, Phím tắt, thông báo |
| iPhone cũ hơn 2 đời | iOS cũ, màn nhỏ |
| Máy tính Chrome và Safari | Trang giới thiệu, quản trị |

Khổ màn hình để thử nhanh trên trình duyệt: 360×740, 375×812, 390×844, 430×932, 768×1024, 1440×900.
Mở thêm từ trong Zalo, Messenger, Facebook (trình duyệt trong app): kiểm hướng dẫn "mở bằng trình duyệt".

## 2. Ba tầng kiểm

1. **Test luật** (tự động, mỗi lần đổi code): ngưỡng cử chỉ, máy trạng thái, phân quyền.
2. **Kịch bản nghiệm thu** (tự động trên local, trước mỗi lần deploy): luồng người dùng qua API và WebSocket, gồm cả ngoại lệ và đi lùi.
3. **Kiểm tay trên máy thật** (trước mỗi lần giao cho Sao và sau mỗi bản APK): theo biên bản ở mục 11.

Không có tầng 3 thì không dùng chữ "đã xong". Chỉ ghi "đã chạy trên môi trường thật, chưa thử trên máy thật".

## 3. Kiểm từng màn hình

Với mỗi màn hình:
- [ ] Không bị tai thỏ, thanh trạng thái, thanh điều hướng che (`env(safe-area-inset-*)`, `100dvh`).
- [ ] Không cuộn ngang ở 360px. Chữ dài (tên 40 ký tự, email dài) không tràn.
- [ ] Vùng bấm tối thiểu 44×44px, cách nhau đủ để không bấm nhầm.
- [ ] Chữ tiếng Việt có dấu hiển thị đúng font, không bị cắt dấu ở dòng trên cùng.
- [ ] Chế độ sáng và tối (nếu có), độ tương phản chữ ≥ 4,5:1.
- [ ] Trạng thái rỗng (chưa có dữ liệu), đang tải, lỗi, thành công: đều có thiết kế, không để màn trắng.
- [ ] Thử mọi tính năng bằng **tài khoản mới tinh, chưa kết nối với ai, trang trống**: không tính năng nào được báo lỗi chỉ vì chưa có dữ liệu.
- [ ] Các nút chính nằm trong tầm ngón cái (nửa dưới màn hình).
- [ ] Không có chữ kỹ thuật lọt ra (mã lỗi, `undefined`, JSON).

## 4. Cử chỉ và chạm

Bắt buộc thử bằng ngón tay thật, không chỉ bằng chuột:
- [ ] Mỗi cử chỉ có đúng một nghĩa. Hai tính năng không dùng chung "giữ" hay "nhấn đúp" ở cùng vùng.
- [ ] Nhấn đúp: không để lại dấu (chấm mực, chọn chữ). Lớp hiện ra sau đó **không bị cú click giả đóng mất hoặc chọn nhầm**.
- [ ] Giữ lâu: không bật menu, chọn chữ, kính lúp của hệ điều hành. Ngón rung nhẹ vẫn tính là giữ yên.
- [ ] Hai ngón co giãn: không phóng to cả trang (`user-scalable=no`, `touch-action: none` trên vùng vẽ).
- [ ] Vuốt từ mép: không xung đột với cử chỉ quay lại của hệ điều hành.
- [ ] Có nút thay thế cho mọi cử chỉ quan trọng (ví dụ nút chuyển chế độ Tẩy bên cạnh "giữ để tẩy").
- [ ] Chạm khi máy bị hủy thao tác (`pointercancel`): không để lại nét, không kẹt trạng thái.
- [ ] Bàn phím ảo mở lên không che ô đang nhập.

## 5. Ngân sách thời gian phản hồi

Đo trên máy Android tầm trung, không đo trên máy tính:

| Thao tác | Ngân sách | Nếu vượt |
|---|---|---|
| Chạm có phản hồi nhìn thấy (rung, đổi màu, hiện lớp) | ≤ 100ms | Hiện khung ngay, làm việc nặng sau |
| Nét vẽ theo tay | ≤ 16ms mỗi khung | Không làm việc nặng khi đang chạm |
| Mở app tới lúc dùng được | ≤ 2 giây với mạng 4G | Vỏ app trong service worker |
| Đồng bộ sang máy kia khi cả hai đang mở | ≤ 300ms | Gửi từng đoạn |
| Lưu ảnh, xuất file | Có trạng thái "Đang lưu…" ngay | Mã hóa nền |

Cách đo: ghi `performance.now()` ở đầu và cuối từng bước, gửi vào log sự kiện ở bản thử. Đo từng bước rồi mới sửa.

## 6. Trạng thái và thông báo lỗi

- [ ] Mỗi thao tác có kết quả rõ: thành công thì nói đã làm gì và ở đâu ("Đã lưu vào Bộ sưu tập, album Love Language").
- [ ] Thất bại thì nói việc người dùng làm được tiếp theo, không nói chung chung "Có lỗi xảy ra".
- [ ] Không báo thành công khi chưa kiểm được kết quả.
- [ ] Lỗi do bản app cũ thì dẫn tới cập nhật, không báo lỗi chung.
- [ ] Mọi nhánh lỗi ghi sự kiện kèm lý do để đọc lại sau.
- [ ] Văn bản tiếng Việt tự nhiên, đọc lên như người nói.

## 7. Mạng, nền, mở lại

- [ ] Chế độ máy bay: app vẫn mở, báo đang chờ mạng, thao tác xếp hàng và gửi đúng một lần khi có mạng.
- [ ] Mạng 3G chậm (DevTools: Slow 3G): có trạng thái tải, không treo.
- [ ] Đưa app xuống nền 10 phút rồi mở lại: kết nối lại, dữ liệu mới về, không mất nét đang dở.
- [ ] Tắt hẳn app rồi mở từ thông báo: vào đúng màn hình.
- [ ] Hai máy cùng lúc: thao tác ở máy A hiện ở máy B, trạng thái "đã xem" đúng.
- [ ] Tối ưu pin bật sẵn (Xiaomi, Samsung): thông báo và việc chạy nền còn đến không.

## 8. Cập nhật và cài đặt

Lỗi ở đây làm mọi bản sửa sau không tới được người dùng, nên thử kỹ nhất:
- [ ] Cài lần đầu theo đúng hướng dẫn trên trang giới thiệu, trên máy chưa từng cài.
- [ ] Cài đè bản mới lên bản cũ: không mất phiên, không mất dữ liệu.
- [ ] **Từ bản cũ nhất còn ngoài kia**, bấm Cập nhật trong app: tải được, cài được.
- [ ] App mới: bấm Cập nhật thì tự tải và mở màn hình cài; lần đầu xin quyền cài ứng dụng.
- [ ] Phần web: deploy bản mới, app đang mở tự làm mới trong vòng 10 phút, không mất nét đang viết.
- [ ] iPhone PWA: mở lại app thấy giao diện mới.
- [ ] Trang cài đặt hiện số phiên bản đang chạy và bản mới nhất kèm ngày.

## 9. Trợ năng và chữ

- [ ] Phóng chữ hệ thống lên 130%: bố cục không vỡ.
- [ ] Nút chỉ có biểu tượng thì có `aria-label` tiếng Việt.
- [ ] Đọc màn hình (TalkBack, VoiceOver) đọc được các nút chính.
- [ ] Không dựa vào màu đơn thuần để báo trạng thái.
- [ ] Giảm chuyển động (`prefers-reduced-motion`): hiệu ứng ngắn lại.

## 10. Cách tự động hóa

- Kịch bản nghiệm thu API và WebSocket: script Node gọi thẳng server local (đăng ký, kết nối, gửi, đã xem, phát lại).
- Kiểm giao diện trên trình duyệt: khổ điện thoại, bắn sự kiện chạm liền nhau (không dùng `sleep`, vì timer bị bóp khi trình duyệt ở nền). Đo bằng `MutationObserver` và `performance.now()`.
- Giả lập bản app cũ trong trình duyệt bằng `window.Capacitor` có plugin thiếu hàm, để thử đường cập nhật và đường lùi.
- Không thay được máy thật cho: cú click giả, giữ lâu của Android, tốc độ nén ảnh, khung web tải file, thông báo đẩy, hình nền.

## 11. Mẫu biên bản kiểm trên máy thật

```
Bản: 0.6.0 (APK mã 5) · web build 0.6.0-xxxx · ngày …
Máy: Samsung S21 Ultra, Android 14 · iPhone 13, iOS 19
Người kiểm: …

| # | Việc | Máy | Kết quả | Ghi chú |
|---|------|-----|---------|---------|
| 1 | Cài đè từ bản cũ nhất | S21 | Đạt / Lỗi | |
| 2 | Viết, tẩy (giữ và nút Tẩy) | S21, iPhone | | |
| 3 | Nhấn đúp trái: chụp, lưu vào Bộ sưu tập | S21, iPhone | | |
| 4 | Nhấn đúp phải: chọn cảm xúc, mưa icon | | | |
| 5 | Máy kia tắt màn hình: "chưa xem", thông báo sau 5 giây | | | |
| 6 | Hình nền khóa đổi sau khi viết | S21 | | |
| 7 | Mở lại app: mưa lại cảm xúc gửi lúc vắng | | | |
| 8 | Đăng nhập Facebook trong app | S21 | | |
```
