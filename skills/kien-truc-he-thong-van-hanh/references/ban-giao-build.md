# Blueprint, Build Brief và bàn giao sang build app

Đọc file này ở bước 7. Mục đích: đóng gói kết quả tư vấn thành hai tài liệu, một cho người ra quyết định và một cho khâu build, rồi theo hệ thống tới lúc chạy thật.

## Mục lục
1. Hai tài liệu đầu ra
2. Mẫu Blueprint
3. Mẫu Build Brief
4. Bàn giao sang skill build app
5. Chia giai đoạn và tiêu chí nghiệm thu
6. Vận hành sau khi chạy thật
7. Audit hệ thống đang chạy
8. Checklist tự rà trước khi giao

## 1. Hai tài liệu đầu ra

| | Blueprint | Build Brief |
|---|---|---|
| Người đọc | Chủ doanh nghiệp, ban lãnh đạo, khách hàng | Người build, skill build app, team tech |
| Trả lời | Vì sao làm, làm gì, được gì, tốn gì | Xây chính xác cái gì, theo thứ tự nào, thế nào là xong |
| Ngôn ngữ | Kinh doanh và vận hành | Kỹ thuật vừa đủ, không mơ hồ |
| Dạng | Một trang Artifact hoặc HTML chỉnh sửa được | Một tài liệu Markdown đặt trong repo dự án |
| Độ dài | Đọc trong 10 phút | Đủ chi tiết để build không phải hỏi lại |

Blueprint làm trước và phải được duyệt. Build Brief chỉ viết sau khi Blueprint được duyệt.

Khi giao Blueprint cho khách của Sao, giữ phần tư duy và phương pháp ở mức kết quả. Không đưa nguyên thang chấm điểm và bộ câu hỏi nội bộ vào tài liệu gửi khách, trừ khi Sao yêu cầu.

## 2. Mẫu Blueprint

```
# Blueprint hệ thống [tên doanh nghiệp hoặc dự án]

## 1. Kết luận
- Gốc vấn đề: [một câu có con số]
- Đề xuất: [làm gì trước]
- Kỳ vọng: [chỉ số nào thay đổi, từ bao nhiêu tới bao nhiêu, trong bao lâu]
- Đầu tư: [chi phí xây, chi phí vận hành hằng tháng, thời gian]

## 2. Doanh nghiệp đang ở đâu
Mô hình, giai đoạn vòng đời, dòng giá trị chính, điểm nghẽn.

## 3. Vận hành hiện tại và tương lai
Sơ đồ luồng hiện tại, sơ đồ luồng mới, bảng so sánh số thao tác theo từng vai.

## 4. Cái gì tự động, cái gì con người quyết
Bảng task đã xếp bậc automation. Danh sách điểm duyệt và người duyệt.

## 5. Kiến trúc hub
Hình sáu lớp. Thực thể lõi. Đầu nối. Nơi lưu dữ liệu và lý do chọn.

## 6. Con số tới tay ai
Bảng chỉ số theo vai, kênh nhận, nhịp nhận. Phác thảo dashboard và các mẫu xuất.

## 7. Lộ trình
Các đợt, mỗi đợt có đầu ra dùng được, thời gian, tiêu chí đạt.

## 8. Chi phí
Xây, vận hành ở mức dùng hiện tại và mức gấp 10, bảo trì.

## 9. Rủi ro và cách xử lý
Kỹ thuật, vận hành, con người, pháp lý về dữ liệu cá nhân, phụ thuộc bên thứ ba.

## 10. Việc doanh nghiệp cần chuẩn bị
Dữ liệu, tài khoản, người phụ trách, quyết định cần chốt.

## 11. Điều chưa biết
Các giả định cần kiểm chứng và cách kiểm.
```

Mục 11 là bắt buộc. Một Blueprint không có điều chưa biết là một Blueprint chưa trung thực.

## 3. Mẫu Build Brief

```
# Build Brief [tên hệ thống] — phiên bản [x.y]

## 1. Bối cảnh trong 5 dòng
Ai dùng, để làm gì, thay cho cái gì, thành công đo bằng gì.

## 2. Phạm vi
Trong phạm vi đợt này. Ngoài phạm vi đợt này. Không bao giờ làm.

## 3. Vai và quyền
Bảng vai, mỗi vai được xem gì, sửa gì, duyệt gì, xuất gì.

## 4. Mô hình dữ liệu
Từng thực thể: trường, kiểu, bắt buộc, ràng buộc, quan hệ, nguồn sự thật.
Bảng ánh xạ mã ngoài. Luật gộp trùng.

## 5. Từ điển sự kiện
Từng action: tên, khi nào phát, ai phát, payload, ai tiêu thụ.

## 6. Máy trạng thái
Từng đối tượng có trạng thái: danh sách trạng thái, luật chuyển theo mẫu
Từ, Sang, Khi, Điều kiện, Tự động, Đồng hồ, Lùi.

## 7. Automation
Từng luồng: kích hoạt bởi gì, các bước, bậc automation, điểm dừng chờ người,
xử lý khi lỗi, cách tắt khẩn cấp.

## 8. Giao diện
Chat: lệnh, nút, mẫu tin, thẻ quyết định, mẫu bản tin.
Màn hình: danh sách màn hình tối thiểu, mục đích mỗi màn hình, dữ liệu hiển thị.

## 9. Đầu nối
Từng hệ thống ngoài: kiểu nối, dữ liệu vào ra, hạn mức, xác thực, đối soát.

## 10. Chỉ số và báo cáo
Thẻ định nghĩa từng chỉ số. Bản tin theo vai. Dashboard. Mẫu xuất.

## 11. Yêu cầu ngoài chức năng
Hiệu năng, bảo mật, sao lưu, log, giám sát, vị trí dữ liệu, chi phí trần hằng tháng.

## 12. Hạ tầng đã chọn
Dịch vụ cụ thể cho từng lớp và lý do. Môi trường thử và môi trường thật.

## 13. Tiêu chí nghiệm thu
Danh sách kịch bản kiểm thử lấy từ bản đồ tình huống, gồm cả ngoại lệ và đi lùi.

## 14. Kế hoạch chuyển đổi
Dữ liệu cũ nhập thế nào, chạy song song bao lâu, đào tạo ai, lúc nào cắt hẳn.

## 15. Nhật ký quyết định
Quyết định, lý do, ngày, người chốt.
```

Luật viết Build Brief:

- Không dùng từ mơ hồ như linh hoạt, thông minh, tối ưu mà không kèm định nghĩa đo được.
- Mọi luật nghiệp vụ viết ở dạng kiểm thử được: khi A và B thì C.
- Mỗi tình huống trong bản đồ tình huống phải xuất hiện ở ít nhất một kịch bản nghiệm thu.
- Điều gì chưa chốt thì ghi rõ là chưa chốt và ai sẽ chốt, không tự điền giả định như thể đã chốt.

## 4. Bàn giao sang skill build app

Skill này quyết định xây cái gì. Skill `build-app-van-hanh` quyết định xây thế nào. Với dự án CRM, nạp thêm `crm-zalo`. Trình tự:

1. Hoàn tất Build Brief và được Sao duyệt.
2. Nạp skill `build-app-van-hanh`.
3. Đưa Build Brief làm đầu vào chính. Chỉ ra đợt nào build trước.
4. Tuân theo quy ước của skill build app về cấu trúc repo, đặt tên, quy trình triển khai. Nếu quy ước đó xung đột với Build Brief ở phần dữ liệu, chỉ số hoặc luồng vận hành thì Build Brief thắng, nhưng phải nêu xung đột cho Sao biết.
5. Trong repo dự án, giữ các file trạng thái để phiên làm việc nào cũng tiếp tục được: file bàn giao ghi phiên bản đang chạy, giai đoạn đang làm, việc dở, việc chờ Sao, các ID quan trọng và lỗi đã biết. File nhật ký quyết định. File thay đổi theo phiên bản. Không bao giờ ghi token hay mật khẩu vào các file này.
6. Khi build phát sinh câu hỏi kiến trúc, dừng build, quay lại skill này để quyết, cập nhật Build Brief và nhật ký quyết định, rồi build tiếp.

Những thay đổi luôn phải quay lại skill này: thêm hoặc đổi thực thể, đổi định nghĩa chỉ số, đổi luật chuyển trạng thái, đổi bậc automation của một task, thêm đầu nối, đổi nơi lưu dữ liệu.

Những thay đổi skill build app tự quyết: giao diện chi tiết, cấu trúc code, thư viện, cách tối ưu hiệu năng, miễn là không đổi hành vi đã mô tả.

## 5. Chia giai đoạn và tiêu chí nghiệm thu

Mỗi giai đoạn ghi theo mẫu:

```
Giai đoạn [n]. [Tên] (phiên bản [x.y])
- Người build làm: [...]
- Phía doanh nghiệp làm: [...]
- Đạt khi: [kịch bản quan sát được, có con số]
- Giá trị nhận được ngay: [...]
```

Thứ tự khuyến nghị:

1. **Dữ liệu nền.** Thực thể lõi, mã định danh, nhập dữ liệu cũ, log sự kiện.
2. **Một luồng chạy xuyên suốt.** Từ đầu tới cuối cho luồng gần tiền nhất, ở bậc 1 và 2.
3. **Chat làm giao diện.** Bot, lệnh, thẻ quyết định, nhắc việc.
4. **Con số tự tới.** Bản tin theo vai, cảnh báo ngưỡng.
5. **Dashboard và xuất.** Ba lớp tổng quan, phân tích, chi tiết, kèm mẫu sheet.
6. **Nâng bậc automation.** Dựa trên số đo từ các giai đoạn trước.
7. **Mở rộng.** Đầu nối và luồng tiếp theo.
8. **Chạy song song và cắt chuyển.** Chạy cùng cách cũ 1 tới 2 tuần, ghi lại điểm vướng, sửa, rồi nghiệm thu.

Tiêu chí nghiệm thu luôn là hành vi quan sát được, ví dụ: tạo một lead thử từ form, trong 1 phút lead có người sở hữu và người đó nhận tin trên Zalo. Để 2 giờ không xử lý thì trưởng nhóm nhận cảnh báo. Không nghiệm thu bằng câu "đã làm xong tính năng X".

## 6. Vận hành sau khi chạy thật

Hệ thống xây xong mới là điểm bắt đầu. Bàn giao kèm:

- **Tài liệu vận hành một trang.** Hệ thống gồm gì, chạy ở đâu, ai có quyền gì, khi gặp sự cố thì làm gì, liên hệ ai.
- **Giám sát.** Cảnh báo khi đầu nối lỗi, khi tin gửi thất bại, khi đối soát lệch, khi chi phí hạ tầng vượt trần.
- **Nhịp rà soát.** Hằng tuần trong tháng đầu, hằng tháng sau đó. Xem tỷ lệ dùng theo vai, tỷ lệ người sửa đề xuất của hệ thống, các ngoại lệ mới phát sinh, bản tin và báo cáo nào không ai mở.
- **Chỉ số sức khỏe của hệ thống.** Tỷ lệ sự kiện được ghi tự động so với nhập tay, tỷ lệ task chạy ở từng bậc automation, thời gian từ sự kiện tới lúc con số tới tay người nhận, số lần phải xử lý ngoài hệ thống.
- **Quy trình thay đổi.** Ai được đề xuất đổi luật, ai duyệt, đổi xong ghi ở đâu.
- **Người sở hữu.** Một người trong doanh nghiệp chịu trách nhiệm về hệ thống, không phải bên xây.

Dấu hiệu hệ thống đang chết dần: người dùng quay lại nhắn riêng và dùng file cá nhân, số ngoại lệ xử lý ngoài luồng tăng, bản tin bị tắt thông báo, quản lý lại hỏi số qua chat. Khi thấy, quay lại bước 3 để tìm tình huống bị bỏ sót.

## 7. Audit hệ thống đang chạy

Khi được nhờ đánh giá một hệ thống có sẵn, chấm theo 8 câu hỏi, mỗi câu từ 0 tới 2:

1. Hệ thống có giải đúng gốc vấn đề của doanh nghiệp không?
2. Mỗi thực thể có một nguồn sự thật duy nhất không?
3. Trạng thái có đổi theo sự kiện thật không, hay do người tự kéo?
4. Hành động có được ghi log đủ để tính chỉ số không?
5. Mỗi vai có nhận được con số của mình tự động không?
6. Người dùng có phải thao tác ít hơn trước không?
7. Các khâu tiền, khách lớn, ngoại lệ có người duyệt và có dấu vết không?
8. Dữ liệu có xuất được, sao lưu được, và có đáp ứng yêu cầu pháp lý không?

Từ 13 trở lên là hệ thống khỏe, chỉ cần tối ưu. Từ 8 tới 12 cần sửa có trọng tâm. Dưới 8 cần xem lại kiến trúc. Với mỗi câu điểm thấp, nêu bằng chứng cụ thể và việc cần làm.

## 8. Checklist tự rà trước khi giao

- Gốc vấn đề phát biểu bằng một câu có con số hoặc có ghi rõ là giả định.
- Đề xuất đúng tầm giai đoạn vòng đời của doanh nghiệp.
- Bản đồ tình huống có đủ luồng chuẩn, biến thể, ngoại lệ, đi lùi.
- Mỗi task có điểm và có bậc automation kèm lý do.
- Mọi khâu tiền, khách lớn, nhân sự, ngoại lệ có điểm duyệt.
- Mỗi vai qua được phép thử tiện lợi.
- Mỗi thực thể có nguồn sự thật. Mỗi chỉ số có thẻ định nghĩa và hành động đi kèm.
- Mỗi vai có bản tin, kênh nhận và nhịp nhận.
- Nơi lưu dữ liệu có lý do chọn, chi phí ở hai mức dùng, và lối thoát.
- Giới hạn và giá của dịch vụ cloud đã được tra lại.
- Có mục rủi ro pháp lý về dữ liệu cá nhân.
- Định danh người dùng bằng tài khoản, không bằng IP.
- Có giá trị dùng được trong 2 tới 4 tuần đầu.
- Có mục điều chưa biết.
- Văn bản là tiếng Việt dễ hiểu, thuật ngữ tiếng Anh dùng trực tiếp, không có tiếng Anh trong ngoặc.
