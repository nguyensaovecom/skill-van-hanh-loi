# Lark: automation, nơi lưu data và app trong app

Đọc file này khi thiết kế hoặc build trên Lark. Trước khi làm thật, chạy giao thức trong `cap-nhat-tai-lieu.md`.

## Mục lục
1. Lark đứng ở đâu trong hub
2. Lark Base làm nơi lưu data
3. Automations và Workflow trong Base
4. App trong app
5. Bot và thẻ tương tác
6. Open Platform API
7. Ba đường điều khiển Lark
8. Lark cùng n8n
9. Khi nào rời Lark Base

## 1. Lark đứng ở đâu trong hub

Lark gom chat, tài liệu, lịch, duyệt, và Base vào một ứng dụng. Với doanh nghiệp đã dùng Lark làm nơi làm việc hằng ngày, đây là cách ngắn nhất để đạt mục tiêu người dùng không phải mở thêm công cụ: dữ liệu, automation, giao diện và thông báo đều nằm trong thứ họ đang mở sẵn.

| Lớp của hub | Thành phần Lark |
|---|---|
| Kênh | Chat nhóm, chat riêng với bot, form của Base |
| Nghiệp vụ | Automations, Workflow của Base, Approval |
| Dữ liệu | Base |
| Phục vụ | Dashboard của Base, Base app, thẻ tin nhắn tương tác, web app nhúng trong Lark |

Lark hợp nhất với doanh nghiệp giai đoạn 1 tới 3 có đội ngũ nội bộ dùng Lark. Khách hàng bên ngoài ở Việt Nam vẫn ở trên Zalo, nên phía khách thường là Zalo và phía nội bộ là Lark, nối với nhau bằng n8n.

Lark và Feishu là hai hệ tách nhau. Doanh nghiệp ngoài Trung Quốc dùng Lark với tên miền `larksuite.com` và API tại `open.larksuite.com`. Feishu dùng `feishu.cn` và `open.feishu.cn`. Tài khoản, app và dữ liệu không dùng chung. Khi đọc tài liệu hay cấu hình công cụ, luôn chọn đúng phía Lark.

## 2. Lark Base làm nơi lưu data

Base là database dạng bảng có giao diện sẵn.

- **Bảng và trường**: văn bản, số, chọn một, chọn nhiều, ngày, người, tệp, liên kết sang bảng khác, lookup, công thức, tự đánh số, thời điểm tạo và sửa, người tạo và sửa.
- **View**: grid, kanban, calendar, Gantt, gallery, form. Mỗi vai một view riêng đã lọc sẵn.
- **Form**: nhập liệu từ người không có quyền vào Base.
- **Dashboard**: biểu đồ dựng trực tiếp trên bảng.
- **Advanced permissions**: phân quyền theo vai tới mức bảng, dòng và trường. Thường cần gói trả phí.

Cách dựng để sau này chuyển đi được:

- Mỗi thực thể một bảng. Mỗi bảng có cột mã nội bộ không đổi, không dùng tên làm khóa.
- Quan hệ dùng trường liên kết, không gõ lại tên.
- Bảng log sự kiện riêng, chỉ thêm dòng, theo mẫu sự kiện trong `hub-du-lieu.md`. Vì Base có giới hạn số dòng, log khối lượng lớn nên đẩy ra ngoài và chỉ giữ trong Base phần gần đây.
- Trường chọn dùng cho trạng thái. Danh sách trạng thái khớp với máy trạng thái đã thiết kế.
- Không để người dùng sửa tay các trường do automation ghi. Khóa bằng quyền.

Giới hạn cần tra trước khi cam kết: số dòng mỗi bảng và mỗi Base theo gói, số lượt chạy automation theo tháng, dung lượng tệp. Các con số này đổi theo gói và theo thời gian. Tra ở trang plans và bài Base limits FAQs trong Help Center.

Mốc tham khảo, lấy từ một bài so sánh gói của bên thứ ba đăng tháng 12/2025, chưa xác nhận được trên trang chính thức của Lark:

| Gói | Số dòng mỗi bảng | Lượt chạy automation mỗi tháng | Phân quyền |
|---|---|---|---|
| Starter, miễn phí | 2.000 | 1.000 | Cơ bản |
| Pro | 20.000 | 50.000 | Tới mức dòng và cột |
| Enterprise | Không nêu | Không nêu | Nâng cao, có thêm trigger webhook |

Dùng bảng này để ước lượng nhanh, ví dụ gói miễn phí không chứa nổi bảng log sự kiện và một doanh nghiệp có 100 đơn mỗi ngày sẽ chạm trần bảng đơn hàng của gói Pro sau khoảng 6 tháng. Trước khi cam kết với khách, xác nhận lại con số trong tài khoản Lark của chính khách.

## 3. Automations và Workflow trong Base

Hai tính năng cùng họ. Automations là dạng một trigger kèm các hành động. Workflow là bản mới hơn dựng trên Automations, cho phép luồng nhiều bước có rẽ nhánh. Tra Help Center để biết danh sách trigger và hành động hiện hành trước khi thiết kế.

Dùng được cho:

- Khi có dòng mới hoặc trường đổi giá trị thì gửi tin Lark cho người phụ trách.
- Tới ngày giờ trong một trường ngày thì nhắc.
- Theo lịch cố định thì gửi tổng hợp.
- Khi form được gửi thì tạo dòng ở bảng khác, gán người.
- Gọi ra ngoài bằng HTTP request tới webhook của n8n khi cần logic vượt khả năng của Base.

Nguyên tắc chia việc giữa automation của Base và n8n:

| Tình huống | Đặt ở |
|---|---|
| Trigger và hành động đều nằm trong Lark, logic đơn giản | Automations hoặc Workflow của Base |
| Cần nối ra Zalo, sàn, Haravan, kế toán | n8n |
| Cần vòng lặp, xử lý lỗi, thử lại, chờ dài, kiểm trùng | n8n |
| Cần chạy khi người không mở Lark và khối lượng lớn | n8n, ghi vào Base qua API |

Ghi lại danh sách automation đang bật trong một bảng hoặc tài liệu: tên, trigger, làm gì, ai sở hữu. Automation rải rác trong nhiều Base mà không ai nhớ là nguồn lỗi khó tìm nhất trên Lark.

## 4. App trong app

Có hai tầng, chọn theo độ phức tạp.

**Tầng 1. Base app, không code.** Biến một Base thành ứng dụng có thanh điều hướng, trang và khối, phân quyền theo vai riêng với Base gốc.

- Tạo từ trang chủ Base bằng New App, hoặc mở một Base có sẵn rồi bấm App ở góc dưới bên trái. Khi tạo từ Base có sẵn, hệ thống nhập view đầu tiên của mỗi bảng, tối đa 20 bảng và 20 dashboard.
- Khối có sẵn: danh sách dạng cơ bản, chi tiết bản ghi, thẻ, tổng hợp, mở rộng. Biểu đồ của dashboard. View grid, kanban, calendar, Gantt, gallery. Pivot table, bộ lọc slicer, ảnh, tab. Khối extension, gồm cả cách nhập URL dịch vụ tùy biến.
- Giới hạn đã ghi nhận: 100 trang và 100 nhóm mỗi app, 200 khối mỗi trang, trong đó tối đa 10 khối danh sách, 10 khối view, 10 pivot, 20 slicer, 10 extension, và 200 khối danh sách trên toàn app.
- Preview theo từng vai trước khi chia sẻ. Chia sẻ bằng link hoặc QR.
- Trên ứng dụng Lark di động, Base app chỉ xem được, không sửa được. Đây là điểm quyết định: vai nào cần nhập liệu trên điện thoại thì dùng form, bot, hoặc tầng 2.

**Tầng 2. Web app nhúng trong Lark, có code.** Tạo custom app trên Lark Developer Console, bật khả năng web app, trỏ tới một trang web do mình dựng. Người dùng mở từ Workplace hoặc từ link trong chat, trang lấy danh tính người dùng Lark qua SDK nên không phải đăng nhập lại. Dữ liệu đọc ghi vào Base qua API hoặc vào database riêng.

Dùng tầng 2 khi cần nhập liệu trên di động, cần luồng nhiều bước, cần giao diện riêng, hoặc cần logic Base app không làm được. Trang web này cũng có thể chính là PWA trong `pwa.md`, dùng chung một bộ code cho trong Lark và ngoài Lark.

Quy tắc chọn: thử tầng 1 trước. Chỉ lên tầng 2 khi có một tình huống vận hành cụ thể mà tầng 1 không phục vụ được.

## 5. Bot và thẻ tương tác

Bot của custom app là cách hiện thực nguyên tắc chat là giao diện trên Lark.

- Bot gửi tin vào nhóm hoặc chat riêng: văn bản, rich text, và thẻ tương tác.
- **Thẻ tương tác** có nút, ô chọn, ô nhập. Người dùng bấm ngay trong chat, Lark gọi về địa chỉ callback của app, app xử lý rồi cập nhật lại chính thẻ đó. Đây là công cụ tốt nhất cho thẻ quyết định: duyệt, từ chối, nhận việc, xác nhận.
- Bot nhận sự kiện tin nhắn khi được nhắc tên trong nhóm hoặc khi được nhắn riêng, qua đăng ký sự kiện của app.
- Bot tùy biến của nhóm dạng webhook chỉ gửi được tin một chiều vào nhóm đó, hợp cho cảnh báo đơn giản.

Thiết kế thẻ: tiêu đề nói rõ việc gì, thân có đủ con số để quyết, tối đa ba nút, sau khi bấm thẻ đổi sang trạng thái đã xử lý kèm tên người bấm và thời điểm.

## 6. Open Platform API

- Tạo custom app trong Developer Console của tổ chức để lấy App ID và App Secret. Bật các quyền cần dùng, phát hành phiên bản app, và admin tổ chức duyệt.
- Hai loại danh tính: `tenant_access_token` cho app hoặc bot hành động nhân danh tổ chức, `user_access_token` cho hành động nhân danh một người dùng sau khi họ ủy quyền.
- App chỉ chạm được tài liệu và Base mà nó được cấp quyền. Lỗi hay gặp nhất là gọi API vào một Base chưa thêm app làm cộng tác viên.
- Base API nằm dưới `/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/records`, có tạo, sửa, tìm, xóa và các bản batch. Batch có giới hạn số bản ghi mỗi lần gọi, tra trang API trước khi viết vòng lặp.
- Mỗi API có hạn mức tần suất riêng ghi trên trang tài liệu. Ghi hàng loạt phải chia lô và có nghỉ giữa các lô. Ghi đồng thời vào cùng một bảng dễ lỗi, nên ghi tuần tự.
- Đăng ký sự kiện để nhận thay đổi: tin nhắn tới bot, bản ghi Base đổi, duyệt xong. Nhận qua địa chỉ HTTP hoặc kết nối dài.
- `app_token` của Base lấy từ URL. Base nằm trong Wiki thì phải đổi node của Wiki sang token thật qua API của Wiki.

Bí mật của app để trong kho bí mật. Không dán App Secret vào chat hay tài liệu.

## 7. Ba đường điều khiển Lark

| Đường | Dùng khi | Ghi chú |
|---|---|---|
| Lark MCP trên máy Sao | Làm việc trong chat hoặc Cowork có nối với máy | Đã thấy bộ công cụ có tạo Base, tạo bảng, liệt kê trường, tạo, tìm, sửa bản ghi, tìm và đọc tài liệu, tạo nhóm, gửi và đọc tin, tìm Wiki. Công cụ chỉ xuất hiện khi máy của Sao đang nối |
| lark-cli, gói `@larksuite/cli` | Có shell, ví dụ Claude Code | Công cụ chính thức của Lark, làm cho cả người và agent |
| Gọi API trực tiếp | Từ n8n hoặc từ code của hub | Dùng node HTTP Request hoặc node Lark cộng đồng |

**lark-cli**
- Cài: `npx @larksuite/cli@latest install`.
- Cấu hình app: `lark-cli config init`. Agent dùng `lark-cli config init --new` để lấy link ủy quyền đưa cho người dùng bấm.
- Đăng nhập: `lark-cli auth login --recommend`, hoặc chỉ định `--domain` và `--scope`. Kiểm tra bằng `lark-cli auth status`.
- Ba lớp lệnh: lệnh tắt có tiền tố `+`, ví dụ `lark-cli calendar +agenda`. Lệnh API ánh xạ một một với endpoint. Lệnh thô `lark-cli api GET /open-apis/...` cho mọi API còn lại.
- Chọn danh tính bằng `--as user` hoặc `--as bot`.
- Phủ các mảng Calendar, Messenger, Docs, Drive, Base, Sheets, Slides, Tasks, Wiki, Contact, Mail, Meetings, Attendance, Approval, OKR, Apps.
- Kèm bộ skill cho agent, ví dụ lark-base, lark-im, lark-doc. Cài bằng `npx skills add larksuite/cli -y -g` khi cần.
- Sau khi ủy quyền, agent hành động dưới danh tính của người dùng trong phạm vi quyền đã cấp. Cấp quyền hẹp vừa đủ việc.

Mỗi phiên cần đụng Lark: kiểm danh sách công cụ xem có bộ Lark MCP không. Có thì dùng. Không có thì nói rõ là chưa nối và làm phần thiết kế, soạn sẵn cấu trúc bảng và automation để áp vào khi nối được.

Luật an toàn trên dữ liệu thật: đọc thì tự do trong phạm vi việc được giao. Tạo Base, bảng, bản ghi mới thì làm được khi Sao đã yêu cầu. Sửa hoặc xóa hàng loạt bản ghi có sẵn, đổi cấu trúc bảng đang dùng, gửi tin vào nhóm có người khác: nêu rõ sẽ làm gì và chờ Sao đồng ý.

## 8. Lark cùng n8n

Mẫu phối hợp hay dùng:

- **Zalo vào, Lark xử lý.** Khách nhắn Zalo → n8n nhận → tạo hoặc cập nhật bản ghi trong Base → bot Lark gửi thẻ cho người phụ trách → người bấm trên thẻ → n8n nhận callback → trả lời khách qua Zalo.
- **Base làm bảng điều khiển của n8n.** Cấu hình, mẫu tin, ngưỡng, danh sách người nhận để trong Base cho người vận hành tự sửa. n8n đọc mỗi lần chạy.
- **n8n làm đồng hồ cho Base.** Lịch nhắc, leo thang, đối soát chạy trên n8n và ghi kết quả về Base.
- **Base gọi n8n.** Automation của Base bắn HTTP request tới webhook n8n khi có thay đổi cần xử lý ngoài Lark.

Tránh vòng lặp: n8n ghi vào Base, automation của Base lại gọi n8n. Đánh dấu nguồn ghi trong một trường và cho automation bỏ qua các thay đổi do hệ thống ghi.

## 9. Khi nào rời Lark Base

Dấu hiệu Base đã chật: bảng tiến gần giới hạn dòng, view mở chậm, nhiều tiến trình cùng ghi gây lỗi, công thức và lookup chồng nhiều tầng khó gỡ, cần báo cáo tổng hợp trên nhiều bảng lớn, cần giao dịch đúng tuyệt đối về tiền và tồn kho.

Lối đi: chuyển tầng vận hành sang database quan hệ như trong `hub-du-lieu.md`, giữ Lark làm giao diện qua bot, thẻ và web app nhúng. Người dùng không đổi thói quen, chỉ đổi nơi dữ liệu nằm. Vì đã dựng Base với mã nội bộ, quan hệ rõ và bảng log riêng, việc chuyển chủ yếu là xuất và nhập.
