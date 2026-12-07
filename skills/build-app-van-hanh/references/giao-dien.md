# Giao diện có cá tính, không giống AI làm

Đọc file này trước khi thiết kế bất kỳ màn hình nào. Nạp thêm skill `frontend-design` khi dựng giao diện trong code và `artifact-design` khi dựng trong chat.

## Mục lục
1. Vì sao app AI làm trông giống nhau
2. Chốt hướng trước khi vẽ
3. Bảy đòn bẩy tạo khác biệt
4. Danh sách dấu hiệu AI làm
5. Giao diện cho app vận hành
6. Quy trình làm việc
7. Phép thử trước khi giao

## 1. Vì sao app AI làm trông giống nhau

Mô hình sinh ra lựa chọn trung bình của mọi thứ nó đã thấy. Không có định hướng thì kết quả luôn là: nền trắng hoặc tím chuyển màu, font Inter, thẻ bo góc đều nhau, bóng đổ nhạt, icon có sẵn, ba cột tính năng, mọi thứ căn giữa. Không sai, nhưng không thuộc về ai.

Muốn khác, phải quyết định trước những thứ mô hình hay tự chọn theo mặc định, và quyết định dựa trên doanh nghiệp cụ thể.

## 2. Chốt hướng trước khi vẽ

Viết ra một đoạn định hướng thiết kế trước khi code, và để Sao duyệt:

- **App này của ai và họ là người thế nào.** Chủ vựa hải sản khác nhân viên agency khác học viên chương trình lãnh đạo.
- **Dùng trong hoàn cảnh nào.** Đứng ở kho, ngồi bàn làm việc, trên xe, ngoài trời nắng.
- **Một tính từ chủ đạo và một tính từ đối trọng.** Ví dụ chắc chắn mà ấm áp, sắc sảo mà điềm tĩnh.
- **Một ẩn dụ vật lý.** Sổ cái, bảng điều khiển tàu, tờ phiếu, quầy hàng, bảng tin. Ẩn dụ quyết định chất liệu, đường nét, cách chuyển động.
- **Nguồn tham chiếu ngoài phần mềm.** Bao bì sản phẩm của doanh nghiệp, biển hiệu, ấn phẩm, kiến trúc cửa hàng.
- **Ba thứ sẽ không làm.**

Nếu doanh nghiệp đã có nhận diện thương hiệu thì lấy màu, font, giọng điệu từ đó. Với NEC, dùng skill `growthops-deck-design` làm nguồn nhận diện.

## 3. Bảy đòn bẩy tạo khác biệt

**Chữ.** Đòn bẩy mạnh nhất và rẻ nhất. Chọn một font tiêu đề có tính cách và một font nội dung dễ đọc, cả hai phải hỗ trợ đủ dấu tiếng Việt. Kiểm bằng các chữ ễ, ữ, ặ, ỡ ở cỡ nhỏ. Dùng thang cỡ chữ có tương phản mạnh, số liệu dùng kiểu số đều cột.

**Màu.** Một màu chủ đạo dùng tiết kiệm, một dải trung tính có sắc độ riêng thay cho xám thuần, một màu nhấn. Màu trạng thái có nghĩa cố định trên toàn app. Nền không nhất thiết trắng: giấy ngà, xám ấm, tối sâu đều đổi hẳn cảm giác.

**Bố cục.** Phá lưới đều một cách có chủ đích: cột lệch, khối lớn cạnh khối nhỏ, khoảng trắng rộng ở nơi quan trọng. Mật độ theo công việc, màn hình vận hành cần dày và quét nhanh, màn hình ra quyết định cần thoáng.

**Hình khối và đường nét.** Chọn một ngôn ngữ và giữ nhất quán: góc vuông sắc, bo lớn mềm, viền mảnh, viền dày, có bóng hay phẳng hẳn. Trộn lẫn là dấu hiệu làm ẩu.

**Chuyển động.** Ít và có nghĩa. Chuyển động cho biết thứ gì vừa đổi, đi từ đâu tới đâu. Số liệu chạy tới giá trị mới, thẻ trượt sang cột mới. Tôn trọng thiết lập giảm chuyển động của máy.

**Giọng chữ.** Chữ trên nút, thông báo lỗi, trạng thái trống viết bằng tiếng Việt tự nhiên của người trong nghề, không dịch máy. Hôm nay chưa có đơn nào hơn là Không có dữ liệu.

**Chi tiết riêng.** Một hai chi tiết chỉ app này có: cách hiển thị mã đơn như con dấu, thanh tiến độ hình sản phẩm, trạng thái trống có hình vẽ tay. Không cần nhiều, cần đúng.

## 4. Danh sách dấu hiệu AI làm

Rà và loại trước khi giao:

- Nền chuyển màu tím sang xanh, chữ chuyển màu.
- Font Inter hoặc font hệ thống cho mọi thứ.
- Mọi thẻ cùng một bán kính bo, cùng một bóng đổ.
- Emoji làm icon, hoặc icon đặt trong ô vuông bo góc màu nhạt ở đầu mỗi thẻ.
- Hàng ô chỉ số bốn cột giống hệt nhau ở đầu mọi trang.
- Tiêu đề kiểu khẩu hiệu chung chung, chữ lấp chỗ trống.
- Hiệu ứng kính mờ, viền phát sáng, hạt lấp lánh không vì lý do gì.
- Mọi khối căn giữa.
- Chế độ tối chỉ là đảo màu.
- Biểu đồ dùng bảng màu mặc định của thư viện.
- Trạng thái trống, đang tải, lỗi bị bỏ quên.

## 5. Giao diện cho app vận hành

Cá tính không được trả giá bằng tốc độ làm việc. Với app vận hành:

- Màn hình đầu là việc của tôi hôm nay, không phải trang chào.
- Thao tác làm nhiều nhất trong ngày đi được trong ba lần chạm.
- Thiết kế cho điện thoại trước, một tay, ngón cái.
- Trạng thái nhìn là hiểu trong nửa giây: màu, hình dạng và chữ cùng nói một điều.
- Danh sách dài có tìm, lọc, sắp xếp, và nhớ lựa chọn theo người dùng.
- Mọi thao tác có phản hồi tức thì, thao tác nguy hiểm có bước lùi.
- Thiết kế đủ năm trạng thái cho mỗi màn hình: trống, đang tải, có dữ liệu, lỗi, không có quyền.
- Tương phản chữ đạt chuẩn đọc được ngoài trời.
- Con số quan trọng to, có so sánh, có đơn vị.

## 6. Quy trình làm việc

1. Viết định hướng thiết kế theo mục 2.
2. Dựng bảng token: màu, chữ, khoảng cách, bo góc, bóng, chuyển động. Mọi thành phần dùng token, không dùng giá trị rời.
3. Dựng một màn hình then chốt ở mức hoàn chỉnh trước, thường là màn hình việc của tôi hoặc dashboard tổng quan. Cho Sao xem trên điện thoại thật.
4. Khi Sao muốn chọn hướng, đưa hai tới ba phương án khác nhau thật sự về chữ, màu và bố cục, không phải ba biến thể của cùng một mẫu.
5. Chốt hướng rồi mới nhân ra các màn hình còn lại.
6. Chụp màn hình sản phẩm thật và nhìn lại như người lạ. Không tin mô tả của chính mình.

Khi Sao gửi một giao diện tham chiếu, phân tích nó theo bảy đòn bẩy ở mục 3 rồi áp nguyên tắc, không sao chép bố cục hay tài sản của sản phẩm khác.

## 7. Phép thử trước khi giao

- Che logo đi, có nhận ra app này thuộc về doanh nghiệp nào không?
- Đặt cạnh ba app dựng bằng AI khác, nó có lẫn vào không?
- Người dùng chính làm được việc chính mà không cần hướng dẫn không?
- Đọc được dưới nắng, bấm được bằng ngón cái không?
- Tiếng Việt hiển thị đủ dấu ở mọi cỡ chữ không?
- Đã qua danh sách ở mục 4 chưa?

Ghi chú nguồn: Sao có gửi một video về cách làm giao diện sáng tạo. Nội dung video chưa đọc được khi viết file này. Khi Sao cho biết tên công cụ, skill hoặc phương pháp trong video, bổ sung vào đây.
