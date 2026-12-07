---
name: "dung-demo-app-van-hanh"
description: "Dựng bản Demo tương tác của một app hoặc hệ thống vận hành thành Artifact gửi khách: tablet và mobile chạy song song, mỗi nút mở màn hình thật, có trang luồng tổng, trang giá trị để chốt sale và trang ý tưởng mở rộng."
---

# Dựng Demo app vận hành bằng Artifact

Dùng khi Sao cần một bản mô phỏng hệ thống để trình bày, gửi khách hoặc chốt sale: "dựng demo", "mô phỏng hệ thống", "bản demo như Bửu Liên Hub", "demo OS cho khách". Mẫu tham chiếu: Bửu Liên Hub và SHJ OS (https://claude.ai/artifact/Ai97e4w9FWeP7iaT46zwsj).

Luôn nạp cùng `kien-truc-he-thong-van-hanh` (đọc nghiệp vụ, luật, vai), `build-app-van-hanh` (khung code) và `he-thiet-ke-giao-dien` (token, trạng thái, tiếng Việt).

## 1. Đọc nguồn trước khi vẽ

- Đọc hết Đặc tả hệ thống, Sơ đồ vận hành, file Tiêu chuẩn thực hiện và Kho ý tưởng mở rộng. Lập bảng: phân hệ → màn hình → nút → luật → vai → thiết bị.
- Mỗi thao tác xếp vào một thiết bị: việc ngồi máy (nhập, duyệt danh sách, cấu hình) vẽ Tablet; việc kiểm trên tay (duyệt, quét QR, nhận thông báo, khách tự thao tác) vẽ Mobile bên cạnh.
- Bám đúng tên phân hệ, mã, trạng thái, công thức của file đặc tả. Không thêm tính năng không có trong file, trừ khi đưa vào trang Ý tưởng mở rộng.
- Demo gửi khách: bỏ mọi phần kéo dữ liệu về Hub riêng của GrowthOps hay của SIA. Không lộ kiến trúc nội bộ của bên làm.

## 2. Cấu trúc Artifact nhiều file

Publish bằng `publish_files`, các file nạp theo đường dẫn tương đối:

```
index.html   khung: nav trái, thanh trên có chọn vai, #view, #toasts, #layer
styles.css   token thương hiệu + khung thiết bị + widget
data.js      dữ liệu mẫu theo bối cảnh Việt Nam, sản phẩm thật của ngành
core.js      helper, công thức nghiệp vụ, quyền, nhật ký, duyệt, router, khung thiết bị
pages.js     Tổng quan, Giá trị, Ý tưởng mở rộng, footer
m-*.js       mỗi nhóm phân hệ một file, mỗi phân hệ một object MODULES[id]
logo.png     chỉ logo bên trình bày (đã tách nền)
```

Giới hạn Artifact: ảnh ngoài bị chặn, nên vẽ sản phẩm bằng SVG; font từ Google Fonts; không dùng alert, print; điều hướng bằng hash `#ten`.

## 3. Khung phân hệ (core.js)

Mỗi phân hệ khai báo:

```js
MODULES.m01={code,short,title,desc,phase,rules:[],steps:[],tLabel,pLabel,tabs,ptabs,
  init(S){}, tablet(S){return {tabs,body}}, phone(S){return {title,who,tabs,body}},
  act:{ten(el,S,e){}}, stepGo(i,S){} };
```

- `renderModule` vẽ: tiêu đề + mô tả + khung Luật hệ thống, thanh bước quy trình, sân khấu Tablet bên trái và Mobile bên phải, footer.
- `refresh()` vẽ lại cả hai màn hình từ `STATE[id]`; `keep()` giữ vị trí cuộn; `setStep(n)` đánh dấu bước đã làm.
- Một bộ ủy quyền sự kiện: `data-a` (click), `data-c` (change), `data-enter` (Enter). `__tab`, `__ptab`, `__step` dựng sẵn; `g:` cho hành động chung như duyệt, chuyển trang.
- Hành động chảy giữa hai máy: `push(title,msg,goto)` hiện thông báo trên điện thoại; `requestApproval(type,detail,onOk)` + `approvalCards()` cho duyệt hai người; `syncBar` cho đồng bộ, nhập hàng loạt; `modal` cho xem trước file, biểu mẫu; `toast` cho kết quả.
- `audit()` ghi nhật ký chuỗi băm cho mọi thao tác; `PERM` + `can()`/`canEdit()` + chọn vai ở thanh trên để khách thấy mỗi vai chỉ thấy đúng việc.
- Công thức nghiệp vụ viết thật trong core.js (giá vốn, giá bán, sổ đối chiếu...) để số trên màn hình tự khớp nhau.

## 4. Mỗi phân hệ phải có

- Mọi tab, section, nút trong đặc tả. Mỗi nút mở một màn hình hoặc trạng thái cụ thể, không có nút chết.
- Ít nhất một luồng đi hết các bước từ Tablet sang Mobile và quay lại (ví dụ: sửa → gửi duyệt → điện thoại duyệt → hiệu lực).
- Ít nhất một chốt chặn hiện rõ (nhập sai giá, cân lệch, bán trùng, thiếu hồ sơ) để khách thấy hệ thống chống sai.
- Nút "Điền mẫu" hoặc preset để người xem thử nhanh không phải gõ.
- Vai không đủ quyền thấy thông báo rõ thay vì màn trống.
- Chữ ngắn, dễ hiểu: mô tả phân hệ 2–3 câu, mỗi luật một dòng, mỗi bước 3–7 chữ.

## 5. Các trang trình bày

1. **Tổng quan (trang đầu):** hero có tên hệ thống, logo bên trình bày và thẻ người trình bày; KPI quy mô; bản đồ hệ thống bấm vào từng phân hệ; giải thích mã định danh nếu có; vòng đời trạng thái; luồng vận hành tự chạy (tab A–E, mỗi bước: ai, làm gì, OS ghi gì, link phân hệ); tiêu chuẩn hạ tầng: các lớp, yêu cầu phi chức năng, bảo mật.
2. **Giá trị (để chốt sale):** nền đậm nổi bật, lấy nguyên các giá trị trong file Tiêu chuẩn; thẻ đánh số lớn, mỗi thẻ có bằng chứng cụ thể; cấu trúc phí; các giai đoạn hợp tác; cam kết bảo hành, bàn giao. Không bịa số; thiếu thì để trống cho Sao điền.
3. **Các phân hệ** theo nhóm, rồi nhóm Nền tảng (cấu hình, phân quyền và bảo mật, đồng bộ kênh bán).
4. **Ý tưởng mở rộng** ở cuối nav: theo giai đoạn, mỗi ý tưởng có quy mô và mức ưu tiên.
5. **Footer** mọi trang: logo, người trình bày, câu "dữ liệu là số minh hoạ", ghi nguồn tham khảo sản phẩm.

## 6. Thiết kế

- Theo phong cách thương hiệu khách hoặc site Sao chỉ định, nhưng không dùng logo khách: chỉ chữ tên (wordmark). Logo duy nhất là của bên trình bày.
- Tablet: viền đen bo lớn, thanh app có wordmark, tên phân hệ, người dùng; cột tab trái. Mobile 300×610 có notch, thanh trạng thái, vùng push, tab dưới.
- Dữ liệu mẫu: tên sản phẩm thật của ngành (tham khảo danh mục công khai), tên người, tiền `1.250.000 ₫`, ngày dd/mm.

## 7. Kiểm trước khi giao

Chạy Playwright với Chrome có sẵn (`/usr/bin/google-chrome`):
- Đi qua mọi route, bấm mọi `[data-a]`, bắt `pageerror` và lỗi console: phải bằng 0.
- Kịch bản luồng chính từng phân hệ (điền, lưu, duyệt trên điện thoại, kiểm chữ hiện ra).
- Đổi vai và kiểm phần bị ẩn.
- Chụp 1440px và 390px, `scrollWidth` không vượt bề ngang; xem ảnh bằng mắt.

Rồi `publish_files` (title, icon), gửi Sao link kèm một dòng tóm tắt. Bản sửa sau dùng cùng slug, `list_files` trước khi publish lại.