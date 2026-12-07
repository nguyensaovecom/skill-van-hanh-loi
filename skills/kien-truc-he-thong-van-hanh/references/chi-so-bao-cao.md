# Cây chỉ số và đường đi của con số

Đọc file này ở bước 6. Đích cuối của mọi hệ thống là đem đúng chỉ số tới tận nơi, cập nhật tự động cho người ở vị trí cần nó.

## Mục lục
1. Từ quyết định ngược về chỉ số
2. Cây chỉ số
3. Chỉ số theo vai
4. Đẩy con số tới người cần
5. Thiết kế dashboard
6. Chọn biểu đồ
7. Xuất dữ liệu và mẫu sheet
8. Dạy đọc dữ liệu

## 1. Từ quyết định ngược về chỉ số

Không bắt đầu từ dữ liệu đang có. Bắt đầu từ quyết định:

1. Vai này ra những quyết định nào, theo nhịp nào?
2. Để quyết đúng, họ cần biết điều gì?
3. Điều đó đo bằng chỉ số nào?
4. Chỉ số đó tính từ sự kiện nào?
5. Sự kiện đó đã được ghi chưa?

Nếu câu 5 là chưa, quay lại bước thiết kế log. Đây là lý do thiết kế chỉ số phải làm trước khi build, không phải sau.

Một chỉ số chỉ đáng có khi nó đổi được một hành động. Với mỗi chỉ số, viết ra: khi con số này lên thì làm gì, khi xuống thì làm gì. Không viết được thì bỏ chỉ số đó.

## 2. Cây chỉ số

Dựng cây từ kết quả kinh doanh xuống hành động hằng ngày.

- **Tầng kết quả.** Doanh thu, lợi nhuận gộp, dòng tiền. Là chỉ số trễ, chỉ để biết đã tới đâu.
- **Tầng động lực.** Các nhân tố nhân với nhau ra kết quả. Ví dụ doanh thu = số lead × tỷ lệ chốt × giá trị đơn trung bình × số lần mua lại.
- **Tầng hoạt động.** Các hành động con người và hệ thống kiểm soát được. Ví dụ thời gian phản hồi đầu tiên, số lần follow mỗi deal, tỷ lệ giao đúng hạn. Là chỉ số sớm, dùng để hành động.

Mẫu cho ba mô hình:

**Thương mại**
- Doanh thu = lượt tiếp cận × tỷ lệ chuyển đổi × giá trị đơn × tần suất mua lại
- Lợi nhuận gộp theo SKU và theo kênh sau chi phí sàn, quảng cáo, vận chuyển, hoàn hàng
- Vòng quay tồn kho, số ngày tồn, tỷ lệ hết hàng, tồn chậm luân chuyển
- Hoạt động: thời gian xử lý đơn, tỷ lệ hủy và hoàn, thời gian trả lời khách

**Dịch vụ B2B**
- Doanh thu = số lead đủ chuẩn × tỷ lệ chốt × giá trị hợp đồng + doanh thu gia hạn
- Biên lợi nhuận theo dự án = doanh thu − giờ công × đơn giá − chi phí ngoài
- Tỷ lệ gia hạn, tỷ lệ bán thêm, số ngày thu tiền
- Hoạt động: thời gian phản hồi lead, số điểm chạm mỗi deal, tỷ lệ task đúng hạn, tỷ lệ giờ tính phí

**Sản xuất**
- Sản lượng đạt chuẩn = công suất × hiệu suất thiết bị × tỷ lệ đạt chất lượng
- Giá thành đơn vị, tỷ lệ hao hụt so với định mức
- Tỷ lệ giao đúng hạn và đủ lượng
- Hoạt động: thời gian dừng máy, thời gian chuyển đổi, tỷ lệ lỗi theo công đoạn, tuổi tồn nguyên liệu

Mỗi chỉ số trong cây cần một thẻ định nghĩa:

| Mục | Nội dung |
|---|---|
| Tên | Ngắn, thống nhất toàn công ty |
| Định nghĩa | Một câu, không gây tranh cãi |
| Công thức | Tử số, mẫu số, điều kiện lọc |
| Nguồn | Bảng và sự kiện nào |
| Nhịp cập nhật | Thời gian thực, giờ, ngày |
| Người sở hữu | Ai chịu trách nhiệm về con số này |
| Ngưỡng | Xanh, vàng, đỏ |
| Hành động | Lên thì làm gì, xuống thì làm gì |

Tranh cãi về định nghĩa chỉ số là nguyên nhân số một khiến người ta mất lòng tin vào dashboard. Chốt định nghĩa bằng văn bản trước khi vẽ biểu đồ.

## 3. Chỉ số theo vai

Mỗi vai có tối đa 5 tới 7 chỉ số chính. Nhiều hơn là không ai đọc.

| Vai | Câu hỏi họ cần trả lời | Nhóm chỉ số | Nhịp |
|---|---|---|---|
| Chủ doanh nghiệp, CEO | Công ty có khỏe không, tiền có đủ không, chỗ nào cần mình | Doanh thu và lợi nhuận so với kế hoạch, dòng tiền, 3 cảnh báo lớn nhất, các việc chờ duyệt | Ngày và tuần |
| Quản lý kinh doanh | Pipeline có đủ không, ai cần hỗ trợ, deal nào đang kẹt | Pipeline theo bước, tỷ lệ chuyển đổi từng bước, deal quá hạn, hiệu suất từng người | Ngày |
| Nhân viên kinh doanh | Hôm nay làm gì trước, mình đang ở đâu so với mục tiêu | Việc tới hạn, deal cần follow, tiến độ chỉ tiêu, thu nhập ước tính | Liên tục |
| Quản lý vận hành | Đơn và việc có chạy đúng hạn không, nghẽn ở đâu | Tồn đọng theo bước, tỷ lệ đúng hạn, ngoại lệ đang mở, năng suất theo người | Ngày |
| Kho, sản xuất | Cần làm gì bây giờ, thiếu gì | Lệnh chờ, hàng sắp hết, lô cần kiểm | Thời gian thực |
| Marketing | Tiền quảng cáo tạo ra gì | Chi phí mỗi lead đủ chuẩn, tỷ lệ lead thành đơn theo nguồn, doanh thu quy về nguồn | Ngày và tuần |
| Kế toán, tài chính | Tiền về đúng chưa, có lệch gì không | Công nợ theo tuổi, đối soát tiền về với đơn, chi phí so với ngân sách | Ngày và tháng |
| Chăm sóc khách hàng | Ai đang chờ, ai sắp rời bỏ | Phiếu đang mở, thời gian phản hồi, khách có dấu hiệu rời bỏ | Liên tục |

Nhân viên tuyến đầu cần danh sách việc hơn là biểu đồ. Quản lý cần ngoại lệ hơn là tổng số. Chủ cần xu hướng và cảnh báo hơn là chi tiết.

## 4. Đẩy con số tới người cần

Dashboard là nơi để đào sâu. Con số hằng ngày phải tự tìm tới người. Thiết kế bốn kiểu đẩy:

| Kiểu | Khi nào | Nội dung | Kênh |
|---|---|---|---|
| Bản tin định kỳ | Giờ cố định mỗi ngày, mỗi tuần | 3 tới 5 con số, so với hôm qua và so với kế hoạch, một câu nhận xét, link xem chi tiết | Tin nhắn riêng hoặc nhóm theo vai |
| Cảnh báo ngưỡng | Ngay khi chỉ số vượt ngưỡng | Chuyện gì, mức nào, ảnh hưởng gì, đề xuất làm gì | Tin nhắn riêng cho người sở hữu chỉ số |
| Thẻ quyết định | Khi có việc chờ người quyết | Ngữ cảnh, con số, đề xuất, nút lựa chọn | Tin nhắn riêng cho người duyệt |
| Trả lời theo yêu cầu | Khi người dùng hỏi | Con số và nguồn | Bot trong chat |

Luật để bản tin không bị tắt thông báo:

- Ngắn, đọc xong trong 10 giây.
- Luôn có so sánh. Một con số đứng một mình không có nghĩa.
- Chỉ nêu điều bất thường. Ngày bình thường thì nói bình thường trong một dòng.
- Mỗi vai một bản tin riêng, không gửi chung một bản dài cho tất cả.
- Giờ gửi khớp với lúc người nhận ra quyết định, ví dụ trước buổi họp sáng.
- Đếm tỷ lệ mở và tỷ lệ bấm xem chi tiết. Bản tin không ai mở thì sửa hoặc bỏ.

Kết quả mong muốn: quản lý không phải vào hệ thống thao tác. Họ nhận con số, nhìn log khi cần hiểu vì sao, và ra quyết định.

## 5. Thiết kế dashboard

Cấu trúc ba lớp, đi từ rộng tới sâu:

1. **Tổng quan.** Các ô chỉ số chính kèm so sánh và xu hướng nhỏ. Nhìn 5 giây biết ổn hay không.
2. **Phân tích.** Biểu đồ theo thời gian, theo nhóm, theo phễu. Trả lời vì sao.
3. **Chi tiết.** Bảng dữ liệu tới từng bản ghi, kèm log hành động của bản ghi đó.

Các biểu đồ liên kết với nhau:

- Bộ lọc chung về thời gian, kênh, người, nhóm sản phẩm áp cho cả trang.
- Bấm vào một phần của biểu đồ này thì các biểu đồ khác lọc theo.
- Từ bất kỳ con số nào cũng đi xuống được danh sách bản ghi tạo nên nó.
- Từ một bản ghi xem được dòng thời gian sự kiện của nó.
- Trạng thái bộ lọc nằm trong link, gửi link cho người khác thì họ thấy đúng thứ mình đang thấy.

Nguyên tắc trình bày:

- Mỗi biểu đồ có tiêu đề là một câu kết luận hoặc một câu hỏi, không phải tên kỹ thuật.
- Mỗi con số chính có kỳ so sánh và mũi tên tăng giảm.
- Màu có nghĩa cố định: một màu cho tốt, một màu cho xấu, màu trung tính cho phần còn lại. Không dùng màu để trang trí.
- Ghi thời điểm dữ liệu được cập nhật lần cuối.
- Xem tốt trên điện thoại, vì chủ doanh nghiệp xem trên điện thoại.
- Cá nhân hóa theo tài khoản: nhớ bộ lọc, thứ tự, mục ghim.

Khi dựng dashboard thật, dùng skill dataviz hoặc skill thiết kế phù hợp đang có để chọn màu và hình thức.

## 6. Chọn biểu đồ

| Muốn thấy | Dùng | Tránh |
|---|---|---|
| Xu hướng theo thời gian | Đường, cột theo thời gian | Tròn |
| So sánh giữa các nhóm | Cột ngang xếp theo giá trị | Cột 3D, quá nhiều màu |
| Tỷ trọng trong tổng | Cột chồng, treemap khi nhiều nhóm | Tròn có hơn 4 phần |
| Rơi rụng qua các bước | Phễu kèm tỷ lệ chuyển đổi từng bước | Chỉ ghi số tuyệt đối |
| Thực tế so với kế hoạch | Cột kèm vạch mục tiêu, bullet chart | Đồng hồ kim |
| Giữ chân khách theo thời gian | Bảng cohort tô màu theo cường độ | Một con số trung bình |
| Quan hệ giữa hai đại lượng | Scatter, ví dụ số lần follow với tỷ lệ chốt | Hai đường trên hai trục khác thang |
| Mật độ theo giờ và ngày | Heatmap | Bảng số thuần |
| Đóng góp vào thay đổi | Waterfall | Hai cột trước sau |
| Dòng chảy giữa các trạng thái | Sankey | Nhiều biểu đồ tròn |
| Tồn đọng theo tuổi | Cột chồng theo nhóm tuổi | Một con số tổng |
| Một con số quan trọng | Ô số lớn kèm so sánh và xu hướng nhỏ | Biểu đồ cho một điểm dữ liệu |

Biểu đồ thông minh là biểu đồ trả lời được câu hỏi tiếp theo của người xem mà họ không phải rời trang. Không phải là biểu đồ lạ mắt.

## 7. Xuất dữ liệu và mẫu sheet

Dù có dashboard, doanh nghiệp vẫn cần sheet để gửi đối tác, nộp báo cáo, làm việc với kế toán. Hệ thống phải tự làm việc này:

- **Xuất từ mọi nơi.** Mọi bảng và mọi biểu đồ có nút xuất ra CSV và XLSX, giữ đúng bộ lọc đang áp.
- **Mẫu sheet dựng sẵn, tự đổ dữ liệu.** Khảo sát các file nội bộ đang làm tay hằng tuần, hằng tháng rồi dựng thành mẫu. Hệ thống tự điền và tự gửi theo lịch.
- **Sheet sống.** Với người quen làm việc trên sheet, đồng bộ một chiều từ hub sang Google Sheet theo lịch. Sheet chỉ để đọc, không ai nhập ngược.
- **Ghi log mọi lần xuất.** Ai xuất, xuất gì, lúc nào.

Các mẫu phổ biến nên có sẵn theo mô hình:

| Nhóm | Mẫu |
|---|---|
| Kinh doanh | Báo cáo doanh số theo ngày, tuần, tháng. Pipeline theo người. Bảng tính hoa hồng. Danh sách khách cần chăm lại |
| Vận hành | Đối soát đơn và vận chuyển. Báo cáo tồn kho và hàng sắp hết. Bảng theo dõi tiến độ dự án. Báo cáo ca |
| Tài chính | Công nợ phải thu theo tuổi. Đối soát tiền về theo kênh. Chi phí theo hạng mục. Lãi gộp theo SKU hoặc theo dự án |
| Nhân sự | Bảng tổng hợp hiệu suất theo người. Bảng chấm công và giờ công theo dự án |
| Đối ngoại | Báo cáo gửi khách hàng. Báo cáo gửi nhà đầu tư hoặc ban lãnh đạo. Đối soát với đối tác |

Mẫu sheet là đầu ra của hệ thống, không phải nơi nhập liệu. Giữ ranh giới này để không quay lại cảnh mỗi người một file.

## 8. Dạy đọc dữ liệu

Khi dữ liệu trở nên rẻ, kỹ năng đọc dữ liệu trở thành kỹ năng căn bản của chủ doanh nghiệp và quản lý. Mỗi dự án nên bàn giao kèm phần này.

Sáu kỹ năng tối thiểu:

1. **Hiểu bảng và quan hệ.** Một dòng là gì, một cột là gì, các bảng nối với nhau qua mã nào. Dùng từ điển dữ liệu của chính hệ thống để dạy.
2. **Phân biệt số tuyệt đối, tỷ lệ và xu hướng.** Doanh thu tăng nhưng tỷ lệ chốt giảm là chuyện khác hẳn.
3. **Luôn hỏi so với cái gì.** So với kỳ trước, với kế hoạch, với nhóm khác.
4. **Đi từ tổng xuống chi tiết.** Thấy con số lạ thì bấm xuống tới bản ghi và log, không đoán.
5. **Phân biệt tương quan và nguyên nhân.** Sale follow nhiều có tỷ lệ chốt cao hơn chưa chắc vì follow, có thể vì họ được chia lead tốt hơn.
6. **Nghi ngờ dữ liệu đúng cách.** Hỏi con số này tính thế nào, từ nguồn nào, cập nhật lúc nào, thiếu gì.

Cách đưa vào dự án:

- Buổi bàn giao có 45 phút đọc dữ liệu trên chính số liệu thật của doanh nghiệp.
- Mỗi chỉ số trên dashboard có nút xem định nghĩa và công thức.
- Cho phép hỏi bot bằng tiếng Việt và bot trả lời kèm cách tính.
- Tuần đầu, bản tin hằng ngày kèm một dòng giải thích cách đọc.
- Với chủ doanh nghiệp muốn đi sâu, hướng dẫn SQL cơ bản trên tầng phân tích với quyền chỉ đọc.

Cảnh báo cần nói với khách: dữ liệu về hành động nhân sự cho biết tương quan, chưa cho biết nguyên nhân. Dùng nó để đặt câu hỏi và thử nghiệm, không dùng làm căn cứ duy nhất để thưởng phạt.
