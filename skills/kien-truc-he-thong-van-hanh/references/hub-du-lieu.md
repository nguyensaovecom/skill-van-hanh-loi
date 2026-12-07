# Hub quản trị và hạ tầng dữ liệu

Đọc file này ở bước 5. Mục đích: thiết kế nơi mọi hệ thống, mọi kênh bán và mọi quy trình đấu vào, với các tầng dữ liệu phân chia rõ để quản trị và truy xuất thuận tiện.

## Mục lục
1. Hình dạng của hub
2. Thực thể và mã định danh
3. Sự kiện và log hành vi
4. Bốn tầng dữ liệu
5. Đầu nối
6. Chọn nơi lưu trữ
7. Cloudflare làm nền cho hub
8. Nhận diện người dùng và cá nhân hóa
9. Phân quyền, bảo mật, pháp lý
10. Sao lưu và lối thoát

## 1. Hình dạng của hub

Hub gồm sáu lớp, từ ngoài vào trong:

1. **Lớp kênh.** Nơi con người và khách hàng chạm vào: Zalo OA, Zalo Bot, Telegram, website, sàn TMĐT, POS, email, form, tổng đài.
2. **Lớp đầu nối.** Nhận webhook, gọi API, đồng bộ định kỳ, nhập file. Chuẩn hóa mọi thứ về cùng một dạng sự kiện.
3. **Lớp sự kiện.** Hàng đợi và sổ ghi sự kiện. Mọi thứ xảy ra đều đi qua đây trước khi tác động tới dữ liệu.
4. **Lớp nghiệp vụ.** Luật chuyển trạng thái, automation, điểm duyệt, đồng hồ nhắc việc.
5. **Lớp dữ liệu.** Bốn tầng mô tả ở mục 4.
6. **Lớp phục vụ.** Bot trả lời, thẻ quyết định, dashboard, báo cáo đẩy, file xuất, API cho hệ thống khác.

Khi vẽ kiến trúc cho khách, vẽ đủ sáu lớp trên một hình, ghi rõ công cụ cụ thể ở mỗi lớp và mũi tên dữ liệu chảy theo hướng nào.

Nguyên tắc nguồn sự thật: mỗi thực thể có đúng một nơi là bản gốc. Nếu doanh nghiệp đã có hệ thống tốt cho một thực thể, ví dụ Haravan giữ sản phẩm và đơn online, phần mềm kế toán giữ sổ sách, thì hub không giành lấy. Hub giữ bản sao để đọc, và giữ bản gốc của những thứ chưa có ai giữ: quan hệ khách hàng xuyên kênh, log hành động, trạng thái công việc, chỉ số.

## 2. Thực thể và mã định danh

Bắt đầu bằng danh sách thực thể lõi và quan hệ giữa chúng. Bộ thường gặp:

- Con người: khách hàng, liên hệ, nhân sự, đối tác, nhà cung cấp.
- Hàng hóa và dịch vụ: sản phẩm, biến thể, gói dịch vụ, bảng giá.
- Giao dịch: lead, deal, báo giá, đơn hàng, hợp đồng, thanh toán, hóa đơn.
- Công việc: dự án, task, phiếu yêu cầu, lệnh sản xuất.
- Vật chất: kho, tồn kho, lô, lô hàng.
- Tổ chức: phòng ban, vai trò, kênh, chi nhánh.

Luật về mã định danh:

- Mỗi bản ghi có một mã nội bộ do hub sinh, không đổi suốt đời, không mang ý nghĩa.
- Mã bên ngoài như mã đơn trên sàn, Zalo user ID, mã khách trong kế toán được lưu ở bảng ánh xạ riêng, một bản ghi có thể có nhiều mã ngoài.
- Gộp khách hàng xuyên kênh bằng số điện thoại và email đã chuẩn hóa, có luật xử lý trùng và có log mỗi lần gộp để gỡ được khi gộp nhầm.
- Mọi bảng có thời điểm tạo, thời điểm sửa, người tạo, người sửa.
- Không xóa cứng. Dùng trạng thái ngừng dùng để giữ lịch sử.

Làm đúng phần này từ ngày đầu là điều kiện để lớn lên không phải làm lại.

## 3. Sự kiện và log hành vi

Đây là phần tạo ra lợi thế dữ liệu. Chỉ cần người thiết kế đủ insight để thêm bước ghi log, doanh nghiệp nhỏ có được thứ ngày trước chỉ công ty lớn có.

Mẫu một sự kiện:

| Trường | Ý nghĩa | Ví dụ |
|---|---|---|
| event_id | Mã duy nhất | evt_01J... |
| occurred_at | Thời điểm xảy ra | 2026-11-10T14:03:22+07:00 |
| actor_type, actor_id | Ai làm: nhân sự, khách, hệ thống, bot | staff, stf_018 |
| action | Động từ chuẩn hóa | deal.quote_sent |
| object_type, object_id | Tác động lên cái gì | deal, deal_2231 |
| channel | Qua kênh nào | zalo_group, web, pos |
| context | Phiên, thiết bị, nguồn, chiến dịch | session, utm |
| payload | Chi tiết | giá trị, trước và sau |
| result | Kết quả | ok, rejected, error |

Ba loại sự kiện cần ghi:

- **Sự kiện nghiệp vụ.** Tạo, sửa, chuyển trạng thái, duyệt, từ chối, gửi, nhận, thanh toán. Ghi đủ 100%.
- **Sự kiện hành vi.** Xem, tìm, bấm, mở, lọc, xuất. Dùng để hiểu sản phẩm nào được quan tâm, báo cáo nào được dùng, màn hình nào thừa.
- **Sự kiện hệ thống.** Lỗi, thời gian phản hồi, lần đồng bộ, lần gửi tin thất bại.

Từ log hành vi sinh ra các tính năng tự động:

- Sản phẩm được xem nhiều tự đưa lên đầu danh sách.
- Tự gắn tag sản phẩm yêu thích cho từng khách và từng nhân sự.
- Giao diện ghi nhớ bộ lọc, cách sắp xếp, cột hiển thị theo từng người.
- Báo cáo ít người mở được đề xuất gỡ bỏ.
- Đo tác động của từng hành động nhân sự lên kết quả: số lần follow, thời gian phản hồi đầu tiên, số báo giá gửi, so với tỷ lệ chốt.

Đặt tên action theo dạng đối_tượng.động_từ ở thì quá khứ, thống nhất toàn hệ thống. Lập từ điển sự kiện ngay từ đầu và coi nó là tài liệu sống.

Log là sổ chỉ ghi thêm. Không sửa, không xóa sự kiện đã ghi, trừ khi phải xóa theo yêu cầu pháp lý về dữ liệu cá nhân, khi đó ẩn danh hóa thay vì xóa cả dòng.

## 4. Bốn tầng dữ liệu

| Tầng | Chứa gì | Đặc tính | Ai dùng | Thời gian giữ |
|---|---|---|---|---|
| 1. Thô | Sự kiện gốc, webhook gốc, file gốc | Chỉ ghi thêm, giữ nguyên trạng | Kỹ thuật, khi cần dựng lại | Lâu dài, lưu trữ rẻ |
| 2. Vận hành | Trạng thái hiện tại của thực thể | Đọc ghi nhanh, nhất quán, có ràng buộc | Lớp nghiệp vụ, bot, màn hình | Luôn hiện hành |
| 3. Phân tích | Bảng đã làm sạch, bảng tổng hợp theo ngày, theo người, theo kênh | Tối ưu cho đọc và tổng hợp | Dashboard, báo cáo, phân tích | Theo nhu cầu, thường vài năm |
| 4. Phục vụ | Con số đã tính sẵn cho từng vai, mẫu xuất, bộ nhớ đệm | Rất nhanh, đúng định dạng người nhận | Người dùng cuối | Ngắn, tính lại được |

Luật chảy: dữ liệu chỉ chảy xuôi từ tầng 1 tới tầng 4. Tầng sau luôn dựng lại được từ tầng trước. Không ai nhập tay vào tầng 3 và 4.

Doanh nghiệp nhỏ có thể đặt cả bốn tầng trong một database, phân biệt bằng tiền tố bảng. Điều quan trọng là tách về mặt khái niệm ngay từ đầu, để khi lớn lên thì tách vật lý mà không đổi logic.

Từ điển dữ liệu là sản phẩm bắt buộc: mỗi bảng, mỗi cột, mỗi chỉ số có định nghĩa một câu, nguồn gốc và người chịu trách nhiệm. Đây cũng là tài liệu để chủ doanh nghiệp và quản lý học đọc database.

## 5. Đầu nối

Các kiểu đấu nối, xếp theo mức ưu tiên:

1. **Webhook.** Hệ thống nguồn đẩy sự kiện sang ngay khi xảy ra. Tốt nhất khi có.
2. **API kéo định kỳ.** Hub hỏi hệ thống nguồn theo lịch. Dùng khi không có webhook hoặc để đối soát.
3. **Nhập file.** Người dùng thả file xuất vào một chỗ cố định, hub tự đọc. Dùng cho hệ thống đóng.
4. **Nhập tay có kiểm soát.** Lựa chọn cuối, qua form ngắn hoặc bot.

Yêu cầu cho mọi đầu nối:

- Lưu bản gốc nhận được vào tầng thô trước khi xử lý.
- Xử lý được việc nhận trùng: cùng một sự kiện tới hai lần không tạo hai bản ghi.
- Thử lại khi lỗi, có giới hạn, và báo người trông coi khi thử hết mà vẫn lỗi.
- Có bước đối soát định kỳ giữa hub và nguồn: số đơn, tổng tiền, tồn kho.
- Ghi rõ hạn mức gọi API của bên thứ ba và thiết kế không vượt.
- Khóa và token để trong kho bí mật, không bao giờ nằm trong code, file tài liệu hay chat.

Khi đề xuất đấu nối với một nền tảng cụ thể như sàn TMĐT, Haravan, KiotViet, Zalo, phần mềm kế toán, hãy tra tài liệu API hiện hành trước khi cam kết. Khả năng và chính sách của các nền tảng này đổi thường xuyên.

## 6. Chọn nơi lưu trữ

Không có lựa chọn đúng cho mọi trường hợp. Chọn theo các câu hỏi: khối lượng dữ liệu, số người ghi cùng lúc, ai trông coi, ngân sách hằng tháng, ràng buộc vị trí lưu trữ, mức phụ thuộc chấp nhận được.

| Lựa chọn | Hợp khi | Điểm mạnh | Giới hạn cần biết |
|---|---|---|---|
| Google Sheet kèm Apps Script | Giai đoạn 1, dưới vài chục nghìn dòng, cần thấy dữ liệu ngay | Rẻ, ai cũng mở được, sửa nhanh | Chậm khi lớn, dễ bị sửa bậy, khó phân quyền, không hợp nhiều người ghi cùng lúc |
| Lark Base, Airtable | Giai đoạn 1 và 2, cần giao diện có sẵn và automation cơ bản | Có form, view, phân quyền, API | Giới hạn số dòng và số lần gọi, phụ thuộc nền tảng, khó làm logic phức tạp |
| Cloudflare D1, R2, Workers | Giai đoạn 2 tới 4, muốn hệ thống riêng, chi phí theo mức dùng, không trông server | Không quản server, mở rộng tự động, chi phí khởi đầu thấp | D1 có giới hạn dung lượng mỗi database, xem mục 7 |
| Postgres được quản lý, ví dụ Supabase, Neon | Giai đoạn 2 tới 4, dữ liệu quan hệ phức tạp, cần SQL mạnh và nhiều kết nối | Chuẩn công nghiệp, nhiều công cụ, dễ tuyển người | Chọn vùng gần Việt Nam, theo dõi chi phí khi lớn |
| Kho dữ liệu phân tích, ví dụ BigQuery, ClickHouse | Giai đoạn 3 trở lên, cần tổng hợp trên hàng chục triệu dòng | Rất nhanh cho phân tích | Thêm một thành phần phải trông coi, chỉ thêm khi tầng phân tích thật sự chậm |
| Hạ tầng đặt tại Việt Nam | Có yêu cầu dữ liệu phải ở trong nước | Đáp ứng ràng buộc vị trí | Ít dịch vụ quản lý sẵn, cần người vận hành |

Khuyến nghị mặc định theo giai đoạn:

- Giai đoạn 1: Sheet hoặc Lark Base làm nơi nhìn và nhập, nhưng log sự kiện vẫn ghi ra một nơi chỉ ghi thêm.
- Giai đoạn 2 và 3: một database quan hệ làm tầng vận hành, object storage cho tầng thô và file, tầng phân tích là các bảng tổng hợp trong cùng database.
- Giai đoạn 4 trở lên: tách tầng phân tích ra kho riêng, thêm quản trị dữ liệu.

Luôn đưa cho khách con số: chi phí hằng tháng ở mức dùng hiện tại và ở mức gấp 10. Tra bảng giá hiện hành trước khi đưa số.

## 7. Cloudflare làm nền cho hub

Cloudflare đủ mạnh để chứa một hub quản trị cho phần lớn doanh nghiệp vừa và nhỏ. Bản đồ dịch vụ theo lớp:

| Nhu cầu | Dịch vụ | Ghi chú |
|---|---|---|
| Chạy logic, nhận webhook, API, bot | Workers | Tính tiền theo lượt gọi, không cần server |
| Giao diện web | Workers hoặc Pages | Gắn tên miền riêng |
| Database quan hệ cho tầng vận hành | D1 | Nền SQLite. Tối đa 10 GB mỗi database ở gói trả phí và 500 MB ở gói miễn phí, không tăng thêm được. Mỗi database xử lý tuần tự từng truy vấn. Thiết kế để chia nhiều database nhỏ theo khách, theo đơn vị hoặc theo năm |
| File, ảnh, chứng từ, tầng thô, bản sao lưu | R2 | Object storage, không tính phí lấy dữ liệu ra |
| Cấu hình, bộ nhớ đệm, phiên | KV | Đọc rất nhanh, ghi chậm lan tỏa, không dùng cho dữ liệu cần nhất quán tức thì |
| Trạng thái cần nhất quán theo từng đối tượng, phòng chat, bộ đếm | Durable Objects | Mỗi đối tượng một nơi xử lý duy nhất |
| Hàng đợi sự kiện, xử lý nền, thử lại | Queues | Tách phần nhận khỏi phần xử lý |
| Quy trình nhiều bước, chờ lâu, có thử lại | Workflows | Hợp với automation có điểm chờ người duyệt |
| Lịch chạy định kỳ | Cron Triggers | Báo cáo ngày, đối soát, nhắc việc |
| Luồng sự kiện vào kho phân tích | Pipelines, R2 Data Catalog, R2 SQL | Bộ Data Platform dựng trên R2 với bảng Iceberg. Còn mới, tra trạng thái và giá hiện hành trước khi dùng cho hệ thống thật |
| Nối tới Postgres bên ngoài | Hyperdrive | Dùng khi tầng vận hành cần Postgres mà vẫn muốn chạy logic trên Workers |
| Bảo vệ truy cập nội bộ | Access | Đăng nhập một lần cho trang quản trị |

Khi nào Cloudflare hợp: hệ thống hướng sự kiện, nhiều webhook, bot chat, dashboard nội bộ, khối lượng dữ liệu vận hành ở mức vài GB, không có người trông server.

Khi nào cân nhắc phương án khác cho tầng dữ liệu: cần truy vấn quan hệ nặng trên một database lớn hơn 10 GB, nhiều tiến trình ghi đồng thời cường độ cao, cần tính năng riêng của Postgres, hoặc có yêu cầu dữ liệu đặt trong lãnh thổ Việt Nam. Khi đó giữ Workers làm lớp logic và đổi tầng vận hành sang Postgres.

Về vị trí dữ liệu: Cloudflare cho phép gợi ý vùng đặt dữ liệu và giới hạn theo một số khu vực pháp lý nhất định. Tra tài liệu hiện hành để biết lựa chọn đang có, và coi dữ liệu trên Cloudflare là dữ liệu lưu ở nước ngoài khi đánh giá nghĩa vụ pháp lý.

Các con số giới hạn và giá trong mục này đúng theo tài liệu Cloudflare tại thời điểm viết skill, tháng 11/2026. Luôn tra lại trước khi đưa vào đề xuất.

## 8. Nhận diện người dùng và cá nhân hóa

Mục tiêu: mọi hành động đều biết của ai, và giao diện hiển thị theo cách từng người muốn.

Cách làm đúng:

- **Định danh bằng tài khoản.** Đăng nhập qua Zalo, Google hoặc số điện thoại. Trong chat, định danh bằng mã người dùng của nền tảng, ánh xạ sang mã nhân sự hoặc mã khách trong hub.
- **Phiên và thiết bị.** Mã phiên và mã thiết bị giúp giữ đăng nhập và nhận ra thiết bị quen.
- **Khách chưa đăng nhập.** Dùng mã ẩn danh lưu ở trình duyệt, gộp vào hồ sơ khi họ để lại số điện thoại hoặc đăng nhập, có thông báo và sự đồng ý phù hợp.
- **Tùy chọn hiển thị.** Lưu theo tài khoản ở phía server: bộ lọc, sắp xếp, cột, trang mở đầu, mục ghim. Đổi máy vẫn giữ nguyên.

Không dùng IP để nhận diện người dùng. IP đổi theo mạng, cả văn phòng dùng chung một IP, một người dùng 4G có IP khác mỗi lần. Dùng IP sẽ hiển thị sai tùy chọn và ghi nhầm hành động của người này cho người kia. IP chỉ nên ghi vào log bảo mật để phát hiện đăng nhập lạ, và được coi là dữ liệu cá nhân.

## 9. Phân quyền, bảo mật, pháp lý

**Phân quyền.** Theo vai và theo phạm vi dữ liệu. Sale thấy khách của mình, trưởng nhóm thấy cả nhóm, chủ thấy tất cả. Quyền xem, quyền sửa, quyền duyệt, quyền xuất tách riêng. Quyền xuất dữ liệu hàng loạt là quyền nhạy cảm nhất và luôn được ghi log.

**Bảo mật tối thiểu.**
- Mã hóa khi truyền và khi lưu.
- Bí mật để trong kho bí mật của nền tảng.
- Xác thực hai lớp cho tài khoản quản trị.
- Thu hồi quyền ngay khi nhân sự nghỉ, có checklist.
- Kiểm tra chữ ký webhook.
- Môi trường thử tách khỏi môi trường thật, không dùng dữ liệu khách thật để thử.

**Pháp lý về dữ liệu cá nhân.** Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP có hiệu lực từ 01/01/2026, thay Nghị định 13/2023. Các điểm ảnh hưởng trực tiếp tới thiết kế:

- Thu thập phải có mục đích rõ và sự đồng ý phù hợp. Thiết kế chỗ ghi nhận sự đồng ý và chỗ rút lại.
- Chủ thể dữ liệu có quyền xem, sửa, xóa. Thiết kế đường thực hiện các yêu cầu này.
- Chuyển dữ liệu cá nhân ra nước ngoài, gồm cả lưu trên cloud nước ngoài và dùng nền tảng nước ngoài để xử lý, có nghĩa vụ đánh giá tác động. Mức phạt cho vi phạm ở mảng này rất nặng.
- Dữ liệu nhân sự cũng là dữ liệu cá nhân, phải xóa hoặc xử lý đúng quy định khi chấm dứt hợp đồng.
- Có một số ngoại lệ cho doanh nghiệp nhỏ, siêu nhỏ và khởi nghiệp.

Skill này không thay tư vấn pháp lý. Trong mọi Blueprint, ghi một mục rủi ro pháp lý về dữ liệu, nêu rõ dữ liệu cá nhân nào được thu, lưu ở đâu, và khuyên khách xác nhận với pháp chế hoặc luật sư. Tra lại văn bản hiện hành vì quy định hướng dẫn còn thay đổi.

**Minh bạch với nhân sự.** Khi hệ thống ghi log hành động để đánh giá tác động tới kết quả, nhân sự phải được biết mình bị ghi gì và dữ liệu đó dùng vào việc gì. Trả lại cho họ con số của chính họ. Hệ thống theo dõi lén làm mất lòng tin và làm bẩn dữ liệu vì người ta sẽ diễn cho hệ thống xem.

## 10. Sao lưu và lối thoát

- Sao lưu tự động hằng ngày ra một nơi khác với nơi chạy chính, và thử khôi phục định kỳ.
- Toàn bộ dữ liệu xuất được ra định dạng mở như CSV, Parquet, SQL dump.
- Ghi rõ trong Blueprint: nếu phải rời nền tảng này thì mất bao lâu và tốn gì.
- Tài liệu và code thuộc về doanh nghiệp, nằm trong repo của họ.
- Có một người trong doanh nghiệp, không phải bên xây, nắm quyền quản trị cao nhất.
