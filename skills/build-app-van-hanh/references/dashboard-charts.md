# Dashboard và thư viện chart Mebius

Đọc file này khi dựng dashboard hoặc bất kỳ màn hình có biểu đồ. Phần chọn loại biểu đồ, cây chỉ số, ba lớp dashboard nằm ở `chi-so-bao-cao.md` của skill kiến trúc. File này lo phần dựng. Nạp thêm skill `dataviz` khi cần quyết định về màu và hình thức.

## Mục lục
1. Thư viện Mebius là gì
2. Giấy phép, đọc kỹ
3. Cách cài
4. Bản đồ component theo câu hỏi kinh doanh
5. Việt hóa và nối dữ liệu thật
6. Biểu đồ liên kết với nhau
7. Khi Mebius không có loại cần dùng
8. Checklist

## 1. Thư viện Mebius là gì

Bộ 62 component biểu đồ có animation cho dashboard và analytics, do Keitoto Studio phát hành tại `https://www.mebius.design/freebies/charts`. Gồm file Figma và code React, TypeScript, Tailwind v4, thêm vào dự án bằng shadcn CLI. Khớp với stack mặc định của skill này.

Thông tin ghi nhận ngày 10/11/2026. Trước khi dùng, mở lại trang và mục Docs của họ, phần shadcn CLI và MCP, để lấy lệnh cài và tên registry hiện hành.

## 2. Giấy phép, đọc kỹ

Trang giấy phép của Mebius tách hai loại:

- **20 trong số các item miễn phí có code React theo giấy phép MIT.** Dùng, sửa, chia sẻ, phân phối lại được, kể cả thương mại, miễn là giữ thông báo bản quyền MIT.
- **Phần còn lại, gồm file Figma, các item miễn phí khác và mọi kit, theo giấy phép riêng của mebius.design.** Được dùng trong dự án cá nhân và thương mại, gồm cả làm cho khách, và được tùy biến. Không được bán lại, chia sẻ lại tệp, biến thành UI kit hay thư viện, đăng công khai để người khác lấy, hay dùng để làm công cụ dựng app. Mỗi giấy phép cho một người.

Hệ quả với việc của Sao:

- Dùng để dựng dashboard cho khách: được.
- Đóng gói các component này vào một skill, template hoặc bộ cài để phát cho người khác: chỉ được với phần MIT, và phải giữ thông báo MIT. Phần còn lại thì không.
- Trước khi đưa một component vào thứ sẽ phân phối, xác định nó thuộc nhóm 20 item MIT hay không. Không chắc thì coi như không.

Đây là đọc hiểu giấy phép, không phải tư vấn pháp lý. Tra lại trang License trước mỗi dự án có phân phối.

## 3. Cách cài

1. Dự án đã có React, TypeScript, Tailwind v4 và đã khởi tạo shadcn.
2. Lấy lệnh thêm component từ trang của từng chart hoặc từ mục Docs. Dạng chung là lệnh `shadcn add` kèm địa chỉ registry của Mebius. Không đoán địa chỉ, chép từ trang.
3. Lệnh cài kéo code về thẳng repo của mình, không phải một gói phụ thuộc. Vì vậy đọc lướt code vừa thêm như đọc code của người lạ: xem nó nhập thư viện gì, có gọi mạng không.
4. Ghi vào DECISIONS.md: component nào, lấy ngày nào, thuộc nhóm giấy phép nào.
5. Mebius có mục hướng dẫn dùng với MCP cho agent. Nếu muốn nối MCP đó, đi qua `kiem-tra-repo` trước.

Sao nói bộ này có prompt chép sẵn cho AI agent. Trang công khai không hiện phần đó. Khi Sao tải về, đưa file prompt vào thư mục `docs/` của dự án để dùng làm tham chiếu.

## 4. Bản đồ component theo câu hỏi kinh doanh

Tên component của Mebius theo ngữ cảnh tài chính. Dùng chúng theo hình dạng dữ liệu, không theo tên.

| Câu hỏi của người xem | Hình dạng | Component Mebius nên xem |
|---|---|---|
| Con số chính hôm nay bao nhiêu, tăng hay giảm | Ô số lớn kèm xu hướng | total-value, total-sales, total-revenue, total-expenses, total-balance |
| Diễn biến theo thời gian | Đường, vùng, cột theo ngày hoặc tháng | cash-flow-area, cash-flow-daily-bar, cash-flow-monthly-bar, financial-trends, growth-trends, monthly-income, revenue-growth |
| Thực tế so với mục tiêu | Tiến độ, vạch mục tiêu | sales-target, saving-progress, budget, budget-health, performance |
| Cơ cấu trong tổng | Cột chồng, radial, phân bổ | category-breakdown, financial-breakdown, asset-allocation, portfolio-allocation, budget-allocation, revenue-by-product-line |
| So sánh giữa các nhóm | Cột, cột hai chiều | sales-performance, average-sales, finance-overview-diverging-bar, finance-overview-stacked-bar, asset-overview-bar |
| Vào và ra, lãi và lỗ | Hai chiều, dòng chảy | finance-overview-flow, cumulative-assets-and-liabilities, profit-margin-analysis, expenses |
| Phân bố và khoảng | Scatter, khoảng giá trị | spending-overview-scatter, spending-overview-range, price-range |
| Theo địa lý hoặc theo nhóm tuổi | Bản đồ, phân nhóm | investment-app-adoption-by-country, investment-app-user-age |
| Tỷ lệ | Tỷ lệ phần trăm kèm xu hướng | customer-rate |
| Tổng quan nhiều chỉ số | Khối tổng hợp | overview, analytics, finance-analytics, income-overview, revenue-overview |

Ánh xạ sang vận hành: cash-flow thành đơn hàng hoặc lead theo ngày, sales-target thành tiến độ chỉ tiêu, category-breakdown thành doanh thu theo kênh, customer-rate thành tỷ lệ chốt, finance-overview-flow thành dòng chảy qua các bước pipeline.

Danh sách tên lấy từ trang ngày 10/11/2026 và có thể đổi. Xem trực tiếp trang để chọn theo hình ảnh.

## 5. Việt hóa và nối dữ liệu thật

Component mẫu đi kèm dữ liệu giả và chữ tiếng Anh. Trước khi dùng:

- Tách dữ liệu ra khỏi component: component nhận dữ liệu qua props, không chứa số liệu cứng.
- Dữ liệu lấy từ tầng phục vụ của hub, đã tính sẵn. Component không tự tính chỉ số.
- Định dạng số kiểu Việt: dấu chấm ngăn hàng nghìn, tiền rút gọn thành triệu và tỷ, ngày theo ngày tháng năm.
- Mọi nhãn bằng tiếng Việt, kiểm font đủ dấu.
- Đổi màu sang token của dự án. Màu tốt và xấu theo quy ước chung của app.
- Thêm ba trạng thái component mẫu thường thiếu: đang tải, không có dữ liệu, lỗi.
- Animation chạy một lần khi xuất hiện và khi số đổi, không lặp vô hạn, và tắt khi máy bật giảm chuyển động.
- Thêm cho mỗi chart: tiêu đề là câu kết luận hoặc câu hỏi, kỳ so sánh, thời điểm cập nhật, nút xem định nghĩa chỉ số, nút xuất dữ liệu.
- Kiểm trên điện thoại. Nhiều chart mẫu thiết kế cho màn hình rộng.

## 6. Biểu đồ liên kết với nhau

Các component là rời nhau. Phần liên kết phải tự dựng:

- Một kho trạng thái bộ lọc chung cho cả trang: khoảng thời gian, kênh, người, nhóm sản phẩm.
- Trạng thái bộ lọc đồng bộ lên URL, để gửi link là người khác thấy đúng góc nhìn.
- Bấm vào một phần của chart thì cập nhật bộ lọc chung, các chart khác lọc theo.
- Từ mọi con số đi xuống được bảng bản ghi tạo nên nó, và từ bản ghi xem được dòng thời gian sự kiện.
- Bộ lọc và bố cục ưa thích lưu theo tài khoản ở server.
- Mọi lần lọc, bấm, xuất đều ghi sự kiện hành vi, để biết chart nào được dùng và chart nào nên gỡ.

## 7. Khi Mebius không có loại cần dùng

Bộ này thiên về tài chính. Các loại hay thiếu cho vận hành: phễu chuyển đổi, bảng cohort, heatmap theo giờ và ngày, Sankey, waterfall, Gantt, bullet chart.

Cách xử lý: dựng thêm bằng cùng thư viện vẽ mà các component Mebius đang dùng trong dự án, đọc code đã cài để biết là thư viện nào, và dùng lại token màu, kiểu chữ, kiểu animation để cả dashboard trông như một bộ. Không trộn hai thư viện biểu đồ trong một dự án trừ khi không còn cách nào.

## 8. Checklist

- Mỗi chart trả lời một câu hỏi có trong cây chỉ số.
- Dữ liệu thật, không còn số mẫu.
- Tiếng Việt và định dạng số đúng.
- Màu theo token, có nghĩa nhất quán.
- Đủ trạng thái tải, trống, lỗi.
- Bộ lọc chung chạy trên mọi chart, có trên URL.
- Đi xuống được tới bản ghi.
- Xuất được CSV và XLSX theo bộ lọc đang áp.
- Xem tốt trên điện thoại.
- Đã ghi nguồn và nhóm giấy phép của từng component.
