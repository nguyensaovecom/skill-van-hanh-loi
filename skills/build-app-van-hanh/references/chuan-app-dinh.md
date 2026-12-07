# Chuẩn nền học từ các app hàng đầu

Đọc file này khi viết Build Brief và trước khi nghiệm thu. Mục đích: app không vấp các vấn đề căn bản mà mọi app tốt đều đã giải, và không bỏ sót nhu cầu lớn của người dùng.

## Mục lục
1. Cách học một app hàng đầu
2. Mười hai nhu cầu lớn
3. Checklist nền theo mảng
4. Mẫu ghi một lần mổ xẻ app
5. Dùng checklist thế nào cho vừa
6. Bộ skill Appllama

## 1. Cách học một app hàng đầu

Không sao chép giao diện hay tài sản của app khác. Học cách họ giải bài toán:

1. Chọn 2 tới 3 app đứng đầu trong đúng loại việc mình sắp làm, cộng một app xuất sắc ở lĩnh vực khác để lấy ý lạ.
2. Dùng thật như người mới: cài, đăng ký, làm việc chính, làm sai một lần, tắt mạng, quay lại sau một ngày.
3. Ghi lại theo luồng, không theo màn hình: từ lúc mở tới lúc xong việc mất mấy bước, chỗ nào họ đoán trước ý mình, chỗ nào họ chặn lỗi.
4. Đọc đánh giá 1 tới 3 sao của họ trên store. Đó là danh sách vấn đề người dùng thật gặp và là cơ hội cho mình.
5. Rút ra nguyên tắc, rồi áp vào ngữ cảnh của mình.

Nguồn tham khảo luồng và màn hình của app hàng đầu: các thư viện mẫu giao diện như Mobbin và Page Flows, hướng dẫn thiết kế chính thức của Apple và Google, và chính trang store của từng app. Tra hiện trạng và điều khoản của từng nguồn trước khi dùng.

## 2. Mười hai nhu cầu lớn

App nào người dùng quay lại hằng ngày cũng giải tốt các nhu cầu này. Rà từng dòng khi viết Build Brief.

| Nhu cầu | Biểu hiện ở app tốt |
|---|---|
| Vào việc ngay | Mở app là thấy việc cần làm, không phải trang chào hay menu |
| Không phải học | Làm được việc chính lần đầu mà không cần hướng dẫn |
| Nhanh | Phản hồi tức thì khi chạm, dữ liệu hiện trước khi tải xong hết |
| Không mất công nhập | Điền sẵn, nhớ lựa chọn cũ, quét mã, chụp ảnh, đọc bằng giọng nói |
| Không mất dữ liệu | Tự lưu, có hoàn tác, mất mạng vẫn giữ được việc đang làm |
| Biết chuyện gì đang xảy ra | Trạng thái rõ: đang gửi, đã gửi, lỗi, và phải làm gì |
| Tìm lại được | Tìm kiếm nhanh, lọc, lịch sử, mục gần đây |
| Được nhắc đúng lúc | Thông báo ít, đúng việc, bấm vào là tới đúng chỗ |
| Kiểm soát được | Sửa được, hủy được, tắt được thông báo, xuất được dữ liệu của mình |
| Tin được | Đăng nhập an toàn, phân quyền rõ, nói thật về dữ liệu |
| Dùng được mọi nơi | Điện thoại và máy tính đồng bộ, một tay, ngoài nắng, mạng yếu |
| Được trả lại giá trị | Thấy kết quả việc mình làm: tiến độ, con số, lời ghi nhận |

## 3. Checklist nền theo mảng

**Lần đầu mở app**
- Giá trị thấy được trước khi phải khai thông tin.
- Đăng ký ít bước nhất, ưu tiên đăng nhập bằng tài khoản có sẵn hoặc mã gửi về điện thoại.
- Xin quyền thông báo, camera, vị trí đúng lúc cần và có giải thích.
- Có dữ liệu mẫu hoặc hướng dẫn ngay trong trạng thái trống.

**Tài khoản và phiên**
- Giữ đăng nhập lâu, không bắt đăng nhập lại vô cớ.
- Khôi phục tài khoản khi mất máy hoặc quên.
- Đăng xuất từ xa, xem thiết bị đang đăng nhập.
- Xóa tài khoản và dữ liệu theo yêu cầu.

**Điều hướng**
- Tối đa 3 tới 5 mục chính ở thanh dưới.
- Nút quay lại luôn đúng nơi người dùng nghĩ.
- Link sâu: mở từ thông báo hay tin nhắn là tới đúng bản ghi.
- Giữ vị trí cuộn và bộ lọc khi quay lại danh sách.

**Danh sách và tìm kiếm**
- Tìm theo điều người dùng nhớ: tên, số điện thoại, mã, không dấu vẫn ra.
- Lọc và sắp xếp nhớ theo người dùng.
- Tải dần, không treo với danh sách dài.
- Kéo để làm mới, có thời điểm cập nhật.

**Nhập liệu**
- Bàn phím đúng loại: số cho số điện thoại, email cho email.
- Kiểm lỗi ngay tại ô, nói rõ sai gì và sửa thế nào.
- Không mất dữ liệu đã nhập khi lỗi hay khi thoát giữa chừng.
- Chọn thay cho gõ, giá trị mặc định là giá trị hay gặp nhất.
- Thao tác nguy hiểm có xác nhận hoặc hoàn tác.

**Năm trạng thái của mỗi màn hình**
- Trống, đang tải, có dữ liệu, lỗi, không có quyền. Thiết kế đủ cả năm.

**Mạng và đồng bộ**
- Mở được khi mất mạng, nói rõ đang offline.
- Thao tác khi mất mạng được xếp hàng và gửi lại, không gửi trùng.
- Hai người sửa cùng lúc có quy tắc rõ.

**Thông báo**
- Phân loại: cần làm ngay, cần biết, có thể bỏ qua. Người dùng tắt được từng loại.
- Không gửi ngoài giờ trừ việc khẩn.
- Gom thông báo cùng loại.
- Đo tỷ lệ mở, loại nào bị bỏ qua thì sửa hoặc bỏ.

**Hiệu năng**
- Màn hình đầu hiện trong khoảng 2 giây trên máy tầm trung và mạng di động.
- Chạm là có phản hồi trong chớp mắt, việc lâu thì có tiến độ.
- Ảnh nén và tải theo cỡ màn hình.
- Chạy mượt trên điện thoại ba năm tuổi.

**Tin cậy và an toàn**
- Phân quyền theo vai kiểm ở server, không chỉ ẩn nút.
- Mọi thay đổi quan trọng có log ai làm, lúc nào.
- Sao lưu tự động và đã thử khôi phục.
- Bí mật không nằm trong code phía người dùng.
- Giới hạn tần suất cho đăng nhập và các hành động nhạy cảm.

**Dễ tiếp cận**
- Tương phản chữ đạt chuẩn, cỡ chữ tôn trọng thiết lập của máy.
- Vùng chạm đủ lớn.
- Không truyền thông tin chỉ bằng màu.
- Tôn trọng thiết lập giảm chuyển động.

**Tiếng Việt và địa phương**
- Font đủ dấu ở mọi cỡ.
- Số, tiền, ngày theo kiểu Việt.
- Tìm kiếm không phân biệt dấu.
- Tên người Việt hiển thị và sắp xếp đúng.

**Hỗ trợ và phản hồi**
- Có chỗ báo lỗi hoặc góp ý ngay trong app, kèm sẵn thông tin phiên bản.
- Thông báo lỗi có mã để tra.
- Có trang trạng thái hoặc cách báo khi hệ thống gặp sự cố.

**Vận hành sau phát hành**
- Biết được app đang lỗi trước khi người dùng báo.
- Cập nhật không làm mất dữ liệu và không bắt cài lại.
- Đo được tính năng nào được dùng, tính năng nào không.
- Có số phiên bản hiển thị trong app.

## 4. Mẫu ghi một lần mổ xẻ app

```
App: <tên>, loại việc: <loại>, ngày xem: <ngày>
Việc chính của người dùng: <một câu>
Số bước từ mở app tới xong việc chính: <n>
Ba điều họ làm rất tốt: ...
Ba điều người dùng chê nhiều nhất trong đánh giá: ...
Cách họ xử lý: lần đầu mở / mất mạng / lỗi nhập / thông báo
Nguyên tắc rút ra cho dự án của mình: ...
Điều sẽ không làm theo, và vì sao: ...
```

Lưu các bản ghi này trong `docs/` của dự án để lần sau không phải xem lại.

## 5. Dùng checklist thế nào cho vừa
6. Bộ skill Appllama

Không phải app nào cũng cần đủ mọi dòng. Chia ba mức theo ô mức độ trong brief:

| Mức | Bắt buộc |
|---|---|
| Thử ý tưởng nhanh | Vào việc ngay, năm trạng thái ở màn hình chính, tiếng Việt |
| Bản dùng thật nội bộ | Thêm: tài khoản và phân quyền, không mất dữ liệu, mạng yếu, thông báo đúng lúc, log, sao lưu, hiệu năng |
| Sản phẩm bán nhiều khách | Toàn bộ checklist, cộng tách dữ liệu theo khách, hỗ trợ, đo sử dụng, pháp lý về dữ liệu |

Khi viết Build Brief, ghi rõ mức đã chọn và các dòng checklist chủ động bỏ qua kèm lý do. Bỏ qua có chủ đích khác với quên.

## 6. Bộ skill Appllama

Nguồn Sao chỉ định: `Appllama/appllama-skills`, giấy phép MIT. Appllama là thư viện màn hình, luồng và mẫu giao diện thật của các app di động doanh thu cao, kèm số liệu doanh thu và lượt tải. Chi tiết kiểm repo ở `kho-repo.md`.

Hai skill:

- **appllama-usage**: cách nghiên cứu qua MCP của Appllama. Tìm app đứng đầu một thể loại, đi qua từng màn hình theo đúng trình tự hành trình, tìm màn hình theo loại và theo thành phần giao diện.
- **appllama-app-design-skill**: chuẩn dựng màn hình cho Expo và React Native, kết thúc bằng vòng kiểm trên máy mô phỏng có quay lại cả luồng.

Ba điều phải biết trước khi dùng:

- MCP là dịch vụ hosted của bên thứ ba, tính theo credit và cần tài khoản. Tra giá hiện hành trước khi đăng ký.
- Skill dựng viết cho app native. Stack mặc định của Sao là PWA, nên lấy nguyên tắc, không lấy mã. Khi dự án cần app native thật thì dùng nguyên bộ.
- Ảnh từ thư viện có watermark và link hết hạn sau khoảng một giờ. Học mẫu, không sao chép màn hình của app khác.

Nguyên tắc rút ra, áp được cho cả PWA:

- **Nghiên cứu trước khi vẽ.** Xem 20 tới 30 màn hình thật cùng loại trước khi viết dòng giao diện đầu tiên. Lấy bộ khung, thứ bậc thông tin, vị trí nút chính, nhịp khoảng cách. Không lấy điểm ảnh.
- **Điều hướng có ngữ pháp.** Đi sâu hơn thì đẩy thêm màn hình, sang chuyện khác thì thay màn hình. Việc trọn gói nhiều bước là hộp toàn màn hình có nút Hủy và Xong, việc chen ngang ngắn là tấm trượt. Cửa một chiều như đăng nhập xong, thanh toán xong thì nút quay lại không được đưa về trạng thái cũ. Các tab ngang hàng, mỗi tab giữ ngăn xếp riêng.
- **Nút quay lại chỉ bị chặn trong hai trường hợp**: đang gửi một yêu cầu không đảo ngược được, và đang có việc chưa lưu.
- **Kiểm đếm trước khi giao, làm như máy**: số màu nhấn phải là 1, mọi bo góc thuộc một thang đã định, emoji trong khung giao diện là 0, chuyển màu không có lý do thương hiệu là 0, một ý định chỉ có một nhãn chữ. Đếm sai là phải sửa, không phải chuyện gu.
- **Một họ xám.** Xám ấm hoặc xám lạnh, không trộn.
- **Chuyển động qua cổng tần suất.** Thứ gặp trăm lần mỗi ngày như chuyển tab, cuộn, quay lại thì để mặc định của nền tảng. Thứ gặp vài chục lần thì gần như không thấy, dưới 150 mili giây. Chỉ thứ hiếm gặp mới đáng có chuyển động rõ. Không nêu được mục đích của chuyển động bằng một từ thì bỏ.
- **Giao đủ vòng trạng thái, không chỉ đường đẹp.** Khung chờ phải đúng hình bố cục cuối, trạng thái trống nói cách lấp đầy, lỗi hiện tại chỗ và cụ thể.
- **Con số viết kiểu sản phẩm**: 1,4 triệu, 38 nghìn, bỏ số 0 thừa.
- **Rung phản hồi là dấu câu**: một lần cho một hành động, không rung khi cuộn.
- **Chưa xong khi chưa xem cả luồng chạy thật.** Ảnh chụp tĩnh không cho thấy điều hướng và chuyển động. Với PWA, quay màn hình cả luồng trên điện thoại thật rồi xem lại.

Các nguyên tắc này bổ sung cho `giao-dien.md`. Khi hai bên khác nhau, nhận diện của doanh nghiệp và định hướng thiết kế đã duyệt thắng.
