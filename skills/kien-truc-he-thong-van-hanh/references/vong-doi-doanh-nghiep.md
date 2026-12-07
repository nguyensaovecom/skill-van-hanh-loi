# Định vị doanh nghiệp theo mô hình và vòng đời

Đọc file này ở bước 1 và 2. Mục đích: biết doanh nghiệp đang ở đâu để đề xuất đúng tầm, không thiếu và không thừa.

## Mục lục
1. Ba mô hình và dòng giá trị
2. Năm giai đoạn vòng đời
3. Bộ câu hỏi chẩn đoán
4. Truy gốc vấn đề
5. Dấu hiệu đề xuất sai tầm

## 1. Ba mô hình và dòng giá trị

Mỗi mô hình có một dòng chảy chính. Hệ thống phải bám theo dòng đó.

| Mô hình | Dòng giá trị chính | Thứ quyết định lãi lỗ | Thực thể lõi | Điểm nghẽn hay gặp |
|---|---|---|---|---|
| Sản xuất | Đơn hàng → kế hoạch → nguyên liệu → sản xuất → kiểm tra → giao → thu tiền | Tỷ lệ hao hụt, hiệu suất máy, tồn kho, giao đúng hạn | Đơn hàng, lệnh sản xuất, định mức, lô, kho | Kế hoạch lệch thực tế, thiếu nguyên liệu, không truy được lô |
| Thương mại | Nguồn hàng → nhập → tồn → kênh bán → đơn → giao → thu tiền → mua lại | Vòng quay tồn kho, biên lợi nhuận theo kênh, chi phí có đơn, tỷ lệ mua lại | Sản phẩm, tồn kho, đơn hàng, khách hàng, kênh | Tồn lệch giữa các kênh, không biết lãi theo SKU, khách không được chăm lại |
| Dịch vụ | Lead → tư vấn → báo giá → hợp đồng → triển khai → nghiệm thu → thu tiền → gia hạn | Tỷ lệ chốt, hiệu suất giờ công, biên lợi nhuận theo dự án, tỷ lệ gia hạn | Lead, deal, hợp đồng, dự án, task, giờ công | Lead rơi, dự án trễ không ai biết, không tính được lãi từng dự án |

Nhiều doanh nghiệp lai. Ví dụ nhập khẩu thực phẩm bán Horeca và bán lẻ là thương mại có dòng dịch vụ B2B. Agency e-commerce là dịch vụ có vận hành kênh bán thay khách. Khi lai, xác định dòng nào mang tiền chính và làm dòng đó trước.

Bốn dòng chảy cần nhìn ở mọi doanh nghiệp: dòng hàng hoặc dòng việc, dòng tiền, dòng thông tin, dòng quyết định. Hệ thống tốt là hệ thống làm cho dòng thông tin chạy nhanh hơn dòng hàng và dòng tiền, để dòng quyết định kịp.

## 2. Năm giai đoạn vòng đời

| Giai đoạn | Quy mô tham khảo | Cách vận hành | Nỗi đau thật | Hệ thống nên có | Không nên làm |
|---|---|---|---|---|---|
| 1. Sống sót | Dưới 10 người | Chủ làm mọi thứ, mọi thứ nằm trong đầu và trong chat | Mất khách vì quên, không biết lãi lỗ | Một nơi ghi khách và đơn, nhắc việc tự động, báo cáo ngày qua chat | ERP, phân quyền nhiều lớp |
| 2. Lặp lại được | 10 đến 30 người | Có vai trò, bắt đầu có quy trình miệng | Mỗi người làm một kiểu, chủ vẫn là nút thắt | Chuẩn hóa một luồng tạo tiền, luật chuyển trạng thái, log hành động | Số hóa cả công ty cùng lúc |
| 3. Mở rộng | 30 đến 100 người | Có quản lý cấp trung, nhiều kênh, nhiều điểm bán | Dữ liệu rời rạc, họp để hỏi số, sai lệch giữa bộ phận | Hub dữ liệu, đấu nối kênh, cây chỉ số theo vai, automation liên bộ phận | Mỗi phòng tự mua một phần mềm |
| 4. Chuyên nghiệp hóa | 100 đến 500 người | Có phòng ban, ngân sách, kiểm soát | Quy trình chậm, phê duyệt tắc, khó kiểm soát rủi ro | Kiểm soát nội bộ trong luồng, tầng dữ liệu phân tích, dự báo, phân quyền theo dữ liệu | Custom mọi thứ mà bỏ qua chuẩn kế toán và tuân thủ |
| 5. Tập đoàn | Trên 500 người, nhiều pháp nhân | Nhiều đơn vị, nhiều hệ thống lõi | Hợp nhất số liệu, quản trị dữ liệu, bảo mật | Kiến trúc tích hợp, master data, data governance, lớp điều hành trên các hệ thống lõi | Thay hệ thống lõi khi chưa có lý do sống còn |

Ba điều rút ra từ việc đi qua cả vòng đời:

- Doanh nghiệp ở giai đoạn 1 và 2 không cần hệ thống của giai đoạn 4, nhưng cần cấu trúc dữ liệu đúng ngay từ đầu. Mã khách hàng, mã sản phẩm, mã đơn và log hành động làm đúng từ ngày đầu thì lên giai đoạn 3 không phải làm lại.
- Mỗi lần chuyển giai đoạn, thứ gãy trước là dòng thông tin. Chủ không còn nhìn thấy hết. Đây là lúc hệ thống có giá trị nhất.
- Big corp mạnh nhờ kỷ luật dữ liệu và kiểm soát trong luồng, không nhờ phần mềm đắt. Hai thứ đó nay doanh nghiệp nhỏ cũng làm được với chi phí thấp.

## 3. Bộ câu hỏi chẩn đoán

Hỏi vừa đủ. Thông tin nào đã có trong hội thoại hoặc tài liệu thì không hỏi lại.

**Về kinh doanh**
- Doanh thu tới từ đâu, theo tỷ lệ nào giữa các kênh và nhóm khách?
- Một đơn hàng hoặc một hợp đồng đi qua những bước nào, mất bao lâu, qua tay những ai?
- Tiền về lúc nào so với lúc giao hàng hoặc giao việc?

**Về con người**
- Có bao nhiêu người, chia vai thế nào, ai báo cáo cho ai?
- Một ngày của từng vai diễn ra thế nào, họ mở những gì, nhắn cho ai?
- Ai là người không thể nghỉ một ngày, vì sao?

**Về quyết định**
- Chủ và quản lý ra những quyết định nào hằng ngày, hằng tuần, hằng tháng?
- Quyết định nào đang ra bằng cảm giác vì thiếu số?
- Con số nào hiện phải đi hỏi mới có, hỏi ai, mất bao lâu?

**Về hệ thống hiện có**
- Đang dùng công cụ nào, dữ liệu gốc của khách hàng, sản phẩm, đơn hàng nằm ở đâu?
- Chỗ nào đang nhập tay hai lần?
- Đã từng triển khai phần mềm nào rồi bỏ, vì sao bỏ?

**Về giới hạn**
- Ngân sách xây và ngân sách vận hành hằng tháng?
- Ai sẽ trông coi hệ thống sau khi bàn giao?
- Có ràng buộc pháp lý, hợp đồng hoặc bảo mật nào không?

Câu hỏi về phần mềm từng bỏ là câu quan trọng nhất. Câu trả lời gần như luôn là vì phải thao tác nhiều hơn mà không được gì.

## 4. Truy gốc vấn đề

Dùng chuỗi hỏi vì sao, dừng khi chạm một trong bốn loại gốc:

1. **Gốc trách nhiệm.** Việc không có người sở hữu rõ ràng. Hệ thống phải gán người sở hữu tự động và leo thang khi quá hạn.
2. **Gốc thông tin.** Người cần biết không biết, hoặc biết trễ. Hệ thống phải đẩy thông tin đúng lúc.
3. **Gốc quy trình.** Bước thừa, bước thiếu, bước sai thứ tự. Sửa quy trình trước khi số hóa.
4. **Gốc động lực.** Làm đúng không được ghi nhận, làm sai không ai thấy. Hệ thống phải làm cho hành động và kết quả nhìn thấy được, gắn với cơ chế thưởng phạt.

Ví dụ: "Sale không cập nhật CRM" → vì cập nhật tốn công → vì CRM tách khỏi nơi họ làm việc thật là Zalo → vì cập nhật không giúp gì cho chính họ. Gốc là thông tin và động lực. Giải pháp là để CRM tự cập nhật từ hành động thật và trả lại cho sale thứ có ích như nhắc follow và gợi ý việc tiếp theo, không phải ép nhập liệu.

Gốc động lực và gốc trách nhiệm không giải được chỉ bằng phần mềm. Khi gặp, nói rõ với khách phần nào hệ thống lo, phần nào phải đổi cơ chế quản lý.

## 5. Dấu hiệu đề xuất sai tầm

- Đề xuất quá lớn: số module nhiều hơn số người dùng chính, thời gian tới lúc có giá trị đầu tiên trên 6 tuần, cần người chuyên trách mà doanh nghiệp không có.
- Đề xuất quá nhỏ: giải một triệu chứng mà để nguyên gốc, tạo thêm một ốc đảo dữ liệu, không nối được vào bước tiếp theo.
- Đề xuất sai dòng: làm đẹp phần hậu cần trong khi nghẽn nằm ở phần tạo doanh thu, hoặc ngược lại.

Quy tắc chọn điểm bắt đầu: chọn luồng gần tiền nhất, đau nhất, và có dữ liệu sạch nhất. Giao giá trị đầu tiên trong 2 đến 4 tuần, rồi mở rộng từ đó.
