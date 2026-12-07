# Tình huống vận hành và tình huống giao tiếp

Đọc file này ở bước 3. Hệ thống thất bại hiếm khi vì thiếu tính năng. Nó thất bại vì người thiết kế không nhìn thấy đủ tình huống thật, nên người dùng phải lách ra ngoài hệ thống.

## Mục lục
1. Mindset vận hành
2. Bản đồ tình huống
3. Tình huống giao tiếp
4. Chat là giao diện
5. Sự kiện đổi trạng thái
6. Thiết kế để khó làm sai
7. Phép thử tiện lợi

## 1. Mindset vận hành

Người thiết kế có mindset vận hành luôn tự hỏi:

- Lúc 9 giờ tối thứ bảy chuyện này xảy ra thì ai xử lý, bằng cái gì?
- Người này đang đứng ở kho, tay đang cầm hàng, họ thao tác kiểu gì?
- Nếu người phụ trách nghỉ ốm thì việc chạy tiếp ra sao?
- Khách đổi ý sau khi đã xác nhận thì hệ thống đi lùi thế nào?
- Khi hai bộ phận hiểu khác nhau, ai có tiếng nói cuối và hệ thống thể hiện điều đó ở đâu?

Quy trình trên giấy mô tả ngày đẹp trời. Vận hành thật gồm phần lớn là ngoại lệ nhỏ. Thiết kế phải có chỗ cho ngoại lệ, nếu không người dùng sẽ xử lý ngoại lệ qua chat riêng và hệ thống mất dữ liệu đúng ở chỗ quan trọng nhất.

## 2. Bản đồ tình huống

Với mỗi luồng chính, lập bảng theo mẫu:

| Mã | Tình huống | Ai khởi phát | Xảy ra ở đâu | Tần suất | Hiện xử lý thế nào | Mất gì khi xử lý chậm hoặc sai | Hệ thống cần làm | Người quyết |
|---|---|---|---|---|---|---|---|---|

Liệt kê đủ bốn nhóm:

**Luồng chuẩn.** Mọi thứ đúng kế hoạch. Thường chỉ chiếm 60 đến 70% số lần thật.

**Biến thể hợp lệ.** Khách mua sỉ khác khách mua lẻ, đơn gấp, đơn trả góp, đơn nhiều điểm giao, khách cũ quay lại, khách do đối tác giới thiệu.

**Ngoại lệ.** Hết hàng sau khi nhận đơn, khách đổi địa chỉ, giao thất bại, hàng lỗi, thanh toán thiếu, nhân sự nghỉ đột xuất, hệ thống bên thứ ba ngừng hoạt động, nhập sai cần sửa.

**Đi lùi.** Hủy, hoàn, đổi, sửa sau khi đã duyệt, mở lại việc đã đóng. Mỗi trạng thái phải có đường lùi rõ ràng và có log.

Cách tìm tình huống: hỏi người làm trực tiếp chứ không chỉ hỏi quản lý, đọc lại lịch sử chat nhóm vận hành một tuần gần nhất, hỏi "lần gần nhất có chuyện rắc rối là chuyện gì". Nhóm chat vận hành là kho tình huống thật tốt nhất.

## 3. Tình huống giao tiếp

Phần lớn công việc trong doanh nghiệp là giao tiếp: hỏi, báo, xin duyệt, nhắc, bàn giao, khiếu nại. Lập bản đồ riêng:

| Loại | Ví dụ | Vấn đề hay gặp | Thiết kế |
|---|---|---|---|
| Hỏi thông tin | Còn hàng không, đơn tới đâu, khách này nợ bao nhiêu | Làm phiền người khác để hỏi thứ đã có trong dữ liệu | Bot trả lời trực tiếp từ hub, ai cũng tự hỏi được |
| Báo cáo | Hôm nay bán bao nhiêu, ca vừa xong thế nào | Người làm tốn công viết, người nhận đọc không hết | Hệ thống tự tổng hợp và đẩy, người chỉ bổ sung nhận xét |
| Xin duyệt | Giảm giá, chi tiền, nghỉ phép, ngoại lệ | Trôi tin, duyệt miệng không có dấu vết | Thẻ duyệt có đủ ngữ cảnh, bấm một nút, tự ghi log và tự thực thi |
| Giao việc | Nhờ làm cái này trước thứ sáu | Không rõ ai nhận, không ai theo | Tin nhắn giao việc tự thành task có người sở hữu và hạn |
| Bàn giao | Ca sáng sang ca chiều, sale sang triển khai | Rơi thông tin ở điểm nối | Bản tóm tắt bàn giao tự sinh từ dữ liệu, người nhận xác nhận |
| Nhắc và leo thang | Việc quá hạn, khách chờ lâu | Nhắc bằng người thì ngại và quên | Nhắc tự động theo luật, quá ngưỡng thì báo lên cấp trên |
| Với khách hàng | Xác nhận đơn, báo giao, chăm sau bán | Mỗi người nhắn một kiểu, quên | Mẫu tin tự động qua kênh chính thức, chỗ nào cần người thì chuyển người |

Với mỗi tình huống giao tiếp, quyết định một trong ba cách: hệ thống làm thay hoàn toàn, hệ thống soạn sẵn và người bấm gửi, hoặc người tự làm và hệ thống chỉ ghi lại.

## 4. Chat là giao diện

Định hướng: con người không thao tác với hệ thống, con người chỉ giao tiếp và quyết định. Chat trên Zalo hay Telegram là giao diện và là nơi lưu dấu vết hội thoại, không phải nơi chứa dữ liệu gốc.

Cách hiện thực:

- **Bot trong nhóm làm việc.** Bot nghe các tín hiệu có cấu trúc như lệnh, nút bấm, mẫu tin, tệp đính kèm, và ghi thành sự kiện vào hub.
- **Hiểu ngôn ngữ tự nhiên có kiểm soát.** Dùng AI để hiểu tin nhắn tự do, nhưng với hành động có hậu quả như tạo đơn, đổi giá, chi tiền thì bot phải hỏi lại xác nhận trước khi ghi.
- **Thẻ quyết định.** Khi cần người quyết, bot gửi một thẻ gồm bối cảnh, con số liên quan, đề xuất, và các nút lựa chọn. Người quyết trong vài giây mà không phải mở gì khác.
- **Trả lời truy vấn.** Ai cũng hỏi được bot về dữ liệu trong phạm vi quyền của mình.
- **Màn hình chỉ cho việc chat không làm tốt.** Bảng nhiều dòng, biểu đồ, cấu hình, nhập hàng loạt. Mở bằng một link từ chat, không đăng nhập lại.

Giới hạn cần nói thật với khách:

- Zalo cá nhân không có API chính thức cho tự động hóa. Dùng Zalo OA, Zalo Bot, ZBS và nhóm có bot theo đúng chính sách. Tra lại chính sách và hạn mức hiện hành trước khi cam kết.
- Chat nhóm ồn. Tách nhóm theo mục đích, tin tự động phải ngắn và có giá trị, nếu không người dùng sẽ tắt thông báo.
- Không phải vai nào cũng hợp chat. Kế toán và kho cần màn hình chuyên dụng. Chat là giao diện mặc định cho quản lý, sale và các vai di chuyển nhiều.
- Chat là bên thứ ba. Mọi thứ quan trọng phải được ghi vào hub ngay, để nếu đổi nền tảng chat thì không mất gì.

## 5. Sự kiện đổi trạng thái

Nguyên tắc: trạng thái của một đối tượng là kết quả tính ra từ các sự kiện đã xảy ra, không phải thứ người dùng tự chọn.

Cách thiết kế một máy trạng thái:

1. Liệt kê trạng thái. Giữ ít, mỗi trạng thái phải khác nhau về việc cần làm tiếp theo.
2. Với mỗi lần chuyển, xác định sự kiện bằng chứng. Ví dụ deal sang "Đã gửi báo giá" khi file báo giá được gửi qua hệ thống, sang "Đã hẹn gặp" khi có lịch được tạo, sang "Thắng" khi có hợp đồng ký hoặc tiền cọc về.
3. Xác định điều kiện đi kèm. Ví dụ không thể sang "Đã giao" nếu chưa có ảnh xác nhận.
4. Xác định hành động tự động khi chuyển. Tạo task, gửi tin cho khách, báo quản lý, cập nhật tồn kho.
5. Xác định đồng hồ. Ở mỗi trạng thái được phép bao lâu, quá thì nhắc ai, quá nữa thì leo thang cho ai.
6. Xác định đường lùi và ai được phép lùi.

Mẫu ghi một luật chuyển trạng thái:

```
Từ: Mới
Sang: Đã liên hệ
Khi: có tin nhắn hoặc cuộc gọi đi tới khách được ghi nhận
Điều kiện: người thực hiện là người sở hữu lead
Tự động: ghi thời gian phản hồi đầu tiên, tạo task follow sau 2 ngày
Đồng hồ: ở trạng thái Mới quá 2 giờ thì nhắc người sở hữu, quá 4 giờ thì báo trưởng nhóm
Lùi: không
```

Khi không bắt được sự kiện bằng chứng một cách tự động, dùng thao tác nhẹ nhất có thể: một nút bấm trong chat, một ảnh chụp, một câu trả lời bot. Không bao giờ yêu cầu mở form dài.

## 6. Thiết kế để khó làm sai

Mục tiêu là nhân sự muốn làm sai cũng khó, và khi sai thì thấy ngay.

- **Chặn tại nguồn.** Trường bắt buộc, chọn từ danh sách thay vì gõ tự do, kiểm tra trùng khi tạo, không cho bỏ bước.
- **Mặc định đúng.** Điền sẵn giá trị hay gặp nhất, người dùng chỉ sửa khi khác.
- **Một lần nhập.** Thông tin nhập ở đâu thì chảy đi mọi nơi cần nó.
- **Quyền theo vai.** Mỗi vai chỉ thấy và chỉ làm được đúng phần của mình.
- **Ngưỡng tự duyệt và ngưỡng phải hỏi.** Giảm giá tới 5% tự làm được, trên đó cần duyệt.
- **Đối soát tự động.** Tiền về so với đơn, tồn hệ thống so với kiểm kê, số giao so với số xuất. Lệch thì báo ngay.
- **Log không sửa được.** Sửa dữ liệu luôn để lại bản ghi ai sửa, sửa gì, lúc nào.

Thiết kế khó làm sai phải đi kèm đường xử lý ngoại lệ chính thức. Nếu chặn cứng mà không có lối xin ngoại lệ nhanh, người dùng sẽ lách bằng dữ liệu giả, và dữ liệu giả tệ hơn không có dữ liệu.

## 7. Phép thử tiện lợi

Trước khi chốt thiết kế, chạy phép thử này cho từng vai:

| Câu hỏi | Đạt khi |
|---|---|
| Số công cụ phải mở trong một ngày thay đổi thế nào? | Giảm hoặc giữ nguyên |
| Số lần nhập tay cùng một thông tin? | Một lần |
| Số thao tác cho việc làm nhiều nhất trong ngày? | Ít hơn hiện tại |
| Người dùng nhận lại được gì cho chính họ? | Có ít nhất một lợi ích trực tiếp |
| Tuần đầu dùng có cần đào tạo không? | Dưới 30 phút, hoặc không cần |
| Khi hệ thống ngừng, họ làm việc tiếp bằng cách nào? | Có phương án dự phòng rõ |

Nếu một vai phải làm nhiều hơn mà không nhận lại gì, vai đó sẽ là chỗ dữ liệu bị bẩn. Sửa thiết kế cho tới khi mọi vai đều đạt.
