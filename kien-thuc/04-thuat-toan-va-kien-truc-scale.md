# Thuật toán và kiến trúc để app chạy mượt và scale

Cập nhật: 21/11/2026 · Nguồn gốc: Docs https://claude.ai/artifact/YQvSt2KkN37qWtV4mSrPso  
Dùng cho skill: kien-truc-he-thong-van-hanh, build-app-van-hanh

## Kết luận

Với stack Cloudflare của bạn, các thuật toán khó nhất như đồng thuận Raft, nhân bản hay cân bằng tải toàn cầu đã được nền tảng làm sẵn. Việc của bạn là hiểu chúng để chọn đúng chỗ đặt dữ liệu, chia tải đúng khóa, và không dựng thứ gì ngược với cách nền tảng vận hành. App chậm hay sập khi scale gần như luôn vì sai ở một trong 10 điểm dưới đây, không phải vì thiếu thuật toán cao siêu.

**10 luật scale cho mọi app bạn xây:**

1. **Ước lượng trước khi chọn.** Số request mỗi giây lúc cao điểm, tỷ lệ đọc trên ghi, dung lượng sau 3 năm, thời gian phản hồi mục tiêu. Ghi vào Blueprint.
2. **Chọn nơi lưu theo mức nhất quán cần có.** KV chỉ cho dữ liệu đọc nhiều, ghi hiếm, chậm 60 giây không sao. Bộ đếm, hạn mức, khóa dùng Durable Object. Dữ liệu nghiệp vụ dùng D1.
3. **Mỗi khóa có một người ghi duy nhất.** Mọi ghi vào cùng một đối tượng nóng đi qua một Durable Object, nên không cần khóa phân tán.
4. **Chia theo đơn vị tự nhiên.** Một D1 cho mỗi khách khi dữ liệu lớn, một Durable Object cho mỗi thực thể nóng. Không dồn mọi thứ vào một đối tượng toàn cục.
5. **Đọc nhiều thì cache, nhưng chống dồn tải.** Khóa cache có phiên bản để không phải xóa cache; gộp các request cùng lúc vào một lần tải.
6. **Việc chậm đi hàng đợi, người nhận chịu được trùng.** Hàng đợi giao ít nhất một lần, nên mọi consumer dùng khóa idempotency.
7. **Không mất sự kiện giữa ghi DB và gửi đi.** Ghi dữ liệu và bản ghi "cần gửi" trong cùng một lần ghi, rồi gửi sau. Đây là mẫu outbox.
8. **Giới hạn tốc độ bằng đúng thuật toán.** Sliding window counter cho hạn mức người dùng, token bucket cho gọi API ngoài có burst.
9. **Tách dữ liệu giao dịch và dữ liệu phân tích.** Báo cáo nặng không chạy trên D1 nghiệp vụ; mỗi D1 xử lý từng truy vấn một.
10. **Chứng minh bằng số đo.** Load test trước khi phát hành, theo dõi p95 và p99, xem lại công suất mỗi tháng.

Một điều cần quyết ngay: app chạy thật nên ở gói Workers Paid $5 mỗi tháng. Gói free chỉ cho 10 ms CPU mỗi request và 50 subrequest, đủ cho trang trình diễn nhưng dễ vỡ với app có AI, băm dữ liệu hay gọi nhiều API.

## Các nguồn đã đọc và giá trị thật cho bạn

Các nguồn trong ghi chú của bạn đều tốt, nhưng giá trị với bạn rất khác nhau. Hai nguồn áp dụng trực tiếp được; các thư viện C++ và Raft chủ yếu để hiểu nền tảng đang làm gì thay bạn. Mình thêm hai nguồn mà ghi chú chưa có: danh sách awesome-scalability và tài liệu của chính Cloudflare.

| Nguồn | Là gì | Giá trị cho bạn | Cách dùng |
| --- | --- | --- | --- |
| [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer) | Tổng hợp thiết kế hệ thống quy mô lớn | Cao. Quy trình 5 bước, CAP, 4 cách cập nhật cache, back pressure, phép tính độ sẵn sàng, con số độ trễ | Áp dụng trực tiếp, đã đưa vào skill |
| [binhnguyennus/awesome-scalability](https://github.com/binhnguyennus/awesome-scalability) | Danh sách bài đọc về scale, độ sẵn sàng, ổn định, hiệu năng | Cao. Gom các mẫu ngắt mạch, timeout, vách ngăn, CQRS, event sourcing từ bài thật của các công ty lớn | Tra cứu khi gặp bài toán cụ thể |
| [theanalyst/awesome-distributed-systems](https://github.com/theanalyst/awesome-distributed-systems) | Bài báo kinh điển: Paxos, Raft, Dynamo, CRDT, SWIM | Trung bình. Hiểu vì sao KV nhất quán chậm, vì sao cần read-your-writes | Nền lý thuyết |
| [talent-plan/tinykv](https://github.com/talent-plan/tinykv) | Khóa tự xây kho key-value phân tán theo mô hình TiKV, 4 dự án từ một máy tới giao dịch MVCC | Thấp cho việc xây app, cao nếu muốn hiểu sâu | Học, không tự xây lại |
| [etcd-io/raft](https://github.com/etcd-io/raft), [hashicorp/raft](https://github.com/hashicorp/raft) | Thư viện Raft chạy trong etcd, Kubernetes, CockroachDB, TiKV | Thấp trực tiếp. Durable Objects và D1 đã lo phần nhất quán cho bạn | Hiểu để biết khi nào không tự làm |
| [Abseil Swiss Tables](https://abseil.io/about/design/swisstables), [Meta folly](https://github.com/facebook/folly) | Thư viện C++ tối ưu sát phần cứng | Thấp trực tiếp vì bạn viết TypeScript. Bài học mang theo: lọc rẻ trước, so sánh đắt sau, như Swiss Tables dùng 7 bit băm để loại ứng viên trước khi so khóa | Bỏ qua khi build, nhớ nguyên lý |
| [TheAlgorithms](https://github.com/TheAlgorithms) | Kho thuật toán giáo dục, bản Python 225 nghìn sao, bản TypeScript 2,9 nghìn | Trung bình. Tra khi cần cài một thuật toán cụ thể như đồ thị, xếp lịch | Tra cứu; kiểm code trước khi dùng vì viết để học |
| Tài liệu Cloudflare: KV, Durable Objects, D1, Queues, giới hạn Workers | Cách nền tảng của bạn thật sự vận hành | Rất cao. Mọi luật trong tài liệu này đều kiểm lại với giới hạn thật | Nguồn sự thật, tra lại mỗi phiên |

## Con số cần nhớ và cách ước lượng tải

Điểm nghẽn đầu tiên của app trên Cloudflare thường không phải Worker, mà là một D1 hoặc một Durable Object bị dồn quá nhiều việc. Vì vậy các con số quan trọng nhất là công suất của từng đơn vị lưu trữ.

| Con số | Giá trị | Ý nghĩa |
| --- | --- | --- |
| [Mỗi D1](https://developers.cloudflare.com/d1/platform/limits/) | Xử lý từng truy vấn một; truy vấn 1 ms thì khoảng 1.000 mỗi giây, 100 ms thì khoảng 10 | Truy vấn chậm làm tắt cả người khác phải chờ |
| D1 khác | 10 GB mỗi DB trên gói Paid; 1.000 truy vấn mỗi lần chạy Worker, gói free 50; `db.batch()` tính là một; 100 tham số mỗi truy vấn | Cloudflare khuyên chia nhiều DB nhỏ theo người dùng, khách hoặc thực thể |
| [Mỗi Durable Object](https://developers.cloudflare.com/durable-objects/platform/limits/) | Khoảng 1.000 request mỗi giây, giới hạn mềm | Một object toàn cục cho cả app là nút cổ chai |
| [KV](https://developers.cloudflare.com/kv/concepts/how-kv-works/) | Nơi khác có thể mất 60 giây hoặc hơn mới thấy thay đổi | Không dùng cho bộ đếm hay trạng thái deal |
| [Workers](https://developers.cloudflare.com/workers/platform/limits/) | Free: 10 ms CPU, 50 subrequest. Paid: mặc định 30 giây CPU, 10.000 subrequest. Cron, Queue, alarm chạy tối đa 15 phút | App thật dùng gói Paid |
| [Độ trễ cơ bản](https://github.com/donnemartin/system-design-primer) | Bộ nhớ 100 ns; đọc SSD 150 µs; vòng mạng trong datacenter 500 µs; vòng mạng xuyên lục địa 150 ms | Mỗi lần gọi ra ngoài đắt gấp nghìn lần tính toán trong bộ nhớ |
| Độ sẵn sàng | 99,9% là khoảng 8 giờ 45 phút ngừng mỗi năm; 99,99% là khoảng 52 phút. Nối tiếp thì nhân: hai khâu 99,9% thành 99,8% | Mỗi API ngoài nằm trên đường chính làm giảm độ sẵn sàng của cả luồng |

**Công thức kiểm nhanh: Luật Little.** Số việc đang xử lý cùng lúc bằng tốc độ đến nhân thời gian xử lý mỗi việc. Với một đơn vị xử lý từng việc một như D1, kết quả lớn hơn 1 là quá tải.

```latex
L = \lambda \times W
```

Hai ví dụ từ chính các app của bạn:

- **MiniCRM 50 sale.** Mỗi sale 2 thao tác mỗi phút, cao điểm gấp 5 lần, thành khoảng 8,3 request mỗi giây. Mỗi request 3 truy vấn, mỗi truy vấn 2 ms, thì D1 bận 8,3 × 3 × 0,002 ≈ 0,05, tức 5% công suất. Rất an toàn.
- **Minigame sự kiện 2.000 người trong 5 phút**, mỗi người 10 request, thành khoảng 66,7 request mỗi giây. Nếu mỗi lượt quay ghi thẳng vào D1 bằng truy vấn 20 ms, D1 bận 66,7 × 0,02 ≈ 1,33. Lớn hơn 1, tức quá tải và bắt đầu trả lỗi overloaded. Cách sửa: gom lượt quay trong Durable Object rồi ghi D1 theo lô mỗi vài giây, hoặc rút truy vấn xuống dưới 5 ms bằng index.

App sự kiện, minigame, livestream là loại có đỉnh tải ngắn và cao; app vận hành nội bộ thường đều và thấp. Loại đầu phải tính đỉnh, loại sau tính trung bình là đủ.

## Nhất quán và chọn nơi lưu

Theo định lý CAP, khi mạng chập chờn, một hệ phân tán phải chọn giữa trả dữ liệu có thể cũ và từ chối trả lời. Mỗi dịch vụ lưu trữ của Cloudflare đã chọn sẵn một phía, nên chọn đúng dịch vụ là đã chọn đúng mức nhất quán.

> [Sơ đồ xem ở bản Docs https://claude.ai/artifact/YQvSt2KkN37qWtV4mSrPso: Chọn nơi lưu · 4 câu hỏi, 5 lựa chọn]

Hỏi từ trên xuống và dừng ở câu đầu tiên trả lời có. Một app thường dùng cả năm, mỗi loại dữ liệu đúng một chỗ.

| Nơi lưu | Mức nhất quán | Giới hạn cần nhớ | Sai lầm hay gặp |
| --- | --- | --- | --- |
| [KV](https://developers.cloudflare.com/kv/concepts/how-kv-works/) | Nhất quán dần; nơi khác có thể 60 giây hoặc hơn mới thấy | Không hợp cho việc ghi cùng một khóa nhiều lần mỗi giây | Dùng KV làm bộ đếm hạn mức hoặc trạng thái deal |
| [Durable Object](https://developers.cloudflare.com/durable-objects/concepts/what-are-durable-objects/) | Nhất quán mạnh, chạy một luồng, có SQLite riêng | Khoảng 1.000 request mỗi giây mỗi object | Một object toàn cục cho cả app |
| [D1](https://developers.cloudflare.com/d1/platform/limits/) | Nhất quán mạnh ở bản chính; bản đọc phụ chậm một chút, dùng Sessions API để đọc đúng dữ liệu mình vừa ghi | Từng truy vấn một; 10 GB mỗi DB | Truy vấn không index làm nghẽn mọi người |
| R2 | Mỗi object ghi xong là đọc được | Không truy vấn theo nội dung | Lưu file trong D1 dưới dạng BLOB |
| Analytics Engine | Ghi rồi đọc theo tổng hợp | Giữ 3 tháng | Dùng làm kho lâu dài hoặc nơi lưu dữ liệu nghiệp vụ |

## Phân mảnh, định tuyến và cân bằng tải

Cloudflare đã cân bằng tải cho Worker trên toàn cầu, nên bạn không cần dựng load balancer cho app. Ba chỗ bạn vẫn phải tự cân bằng: chia dữ liệu ra nhiều nơi lưu, chọn nhà cung cấp AI hoặc API ngoài, và chia việc cho người.

**Chia dữ liệu theo khóa tự nhiên**

- **Theo khách hàng:** mỗi khách một D1 khi dữ liệu khách có thể lớn, hoặc khi hợp đồng đòi tách biệt. Hub giữ bảng ánh xạ từ `tenant_id` sang database. App nhỏ nhiều khách thì dùng chung một D1, cột `tenant_id` có index.
- **Theo thực thể nóng:** mỗi deal đang được nhiều người sửa, mỗi phòng minigame, mỗi bộ đếm hạn mức là một Durable Object đặt tên theo mã của nó. Gọi theo tên thì mọi request của cùng một mã tự đến đúng một object, như băm nhất quán mà không phải tự viết.
- **Theo thời gian:** dữ liệu sự kiện và log chia theo ngày hoặc tháng, như tầng thô trên R2.
- **Tránh khóa nóng:** một bộ đếm toàn cục nhận hơn 1.000 lượt ghi mỗi giây thì chia thành N object con theo `hash(user) % N`, đọc thì cộng lại. Đây là bộ đếm phân mảnh.

**Thuật toán cân bằng tải và nơi dùng**

| Thuật toán | Cách làm | Dùng trong hệ của bạn |
| --- | --- | --- |
| Round robin có trọng số | Chia lần lượt, nơi mạnh hơn nhận nhiều hơn | Chia lead cho sale theo công suất từng người |
| Ít tải nhất | Gửi cho nơi đang ít việc nhất | Chia lead theo số deal đang mở của sale |
| Hai lựa chọn ngẫu nhiên | Bốc ngẫu nhiên 2 nơi, chọn nơi ít tải hơn. Gần tốt như ít tải nhất mà không phải xem hết | Chọn giữa các làn AI cùng mức ưu tiên, tránh mọi request cùng dồn vào làn đang đẹp nhất |
| Theo độ trễ trung bình trượt | Chấm mỗi nơi bằng độ trễ gần đây, lần gần nhất nặng ký hơn | Điểm sức khỏe kết nối của AI Gateway |
| Dính theo khóa | Cùng một khóa luôn về cùng một nơi | Khách cũ quay lại về đúng sale cũ; một lô viết mô tả dùng một làn AI |

Chia lead cho sale thực chất là bài toán cân bằng tải. Cách tốt cho MiniCRM: khách cũ về sale cũ; khách mới dùng hai lựa chọn ngẫu nhiên trong nhóm sale đúng ngành, so theo số deal đang mở chia cho công suất; sale nghỉ phép có trọng số 0. Việc chọn chạy trong một Durable Object của nhóm sale, nên hai lead đến cùng lúc không bị chia trùng.

## Cache và chống dồn tải

Cache là cách rẻ nhất để app nhanh, và cũng là nguồn lỗi khó tìm nhất vì dữ liệu cũ. Luật của bạn: cache dữ liệu dùng chung đọc nhiều, không cache quyết định quyền truy cập hay số dư tiền.

| Cách cập nhật | Cách làm | Điểm yếu | Dùng khi |
| --- | --- | --- | --- |
| [Cache-aside](https://github.com/donnemartin/system-design-primer) | Đọc cache, trượt thì đọc DB rồi ghi vào cache | Lần trượt tốn 3 bước; có thể cũ tới hết TTL | Mặc định cho hầu hết trường hợp |
| Write-through | Ghi cache và DB cùng lúc | Ghi chậm; cache nhiều dữ liệu không ai đọc | Dữ liệu vừa ghi là được đọc ngay |
| Write-behind | Ghi cache trước, ghi DB sau | Mất dữ liệu nếu cache hỏng trước khi ghi | Gom lượt ghi dồn dập vào Durable Object rồi ghi D1 theo lô, như minigame |
| Refresh-ahead | Làm mới trước khi hết hạn | Đoán sai thì tốn công | Bảng giá vàng, tỷ giá, danh mục sản phẩm |

**Các tầng cache trên Cloudflare, từ gần tới xa:** HTTP cache của trình duyệt; Cache API trong từng vùng của Cloudflare; KV toàn cầu, chậm tới 60 giây; Durable Object khi cần một bản duy nhất đúng tuyệt đối.

**Ba kỹ thuật cần có:**

- **Khóa cache có phiên bản.** Khóa chứa `updated_at` hoặc số phiên bản, ví dụ `product:88:v14`. Dữ liệu đổi thì khóa đổi, không phải xóa cache cũ ở khắp nơi. Đây là cách tránh bài toán xóa cache, phần khó nhất của cache.
- **Trả bản cũ trong lúc làm mới.** Khi hết hạn, trả ngay bản cũ cho người dùng và làm mới ở nền bằng `ctx.waitUntil`. Người dùng không bao giờ phải chờ lần trượt.
- **Chống dồn tải khi cache hết hạn.** Khi một khóa phổ biến hết hạn, hàng trăm request cùng lúc đổ về DB. Chặn bằng ba cách: gộp request đang chờ cùng khóa vào một lần tải trong Durable Object; cộng vài giây ngẫu nhiên vào TTL để các khóa không hết hạn cùng lúc; làm mới sớm một cách ngẫu nhiên khi khóa gần hết hạn.

Không cache: kết quả kiểm quyền, số dư và công nợ, tồn kho đang bán nhanh, dữ liệu cá nhân trong cache dùng chung.

## Giới hạn tốc độ, hàng đợi và giao nhận đáng tin cậy

Mỗi lần gọi qua mạng đều có thể chậm, lỗi hoặc đến hai lần. Hệ thống đáng tin cậy không phải hệ thống không bao giờ lỗi, mà là hệ thống lặp lại một việc bao nhiêu lần cũng cho cùng kết quả.

**Thuật toán giới hạn tốc độ**

| Thuật toán | Đặc điểm | Dùng cho |
| --- | --- | --- |
| Cửa sổ cố định | Rẻ nhất; cho lọt gấp đôi ở ranh giới hai cửa sổ | Chặn thô, giới hạn theo ngày |
| [Cửa sổ trượt ước lượng](https://blog.cloudflare.com/counting-things-a-lot-of-different-things/) | Chỉ lưu 2 số, cửa sổ trước và cửa sổ hiện tại; cửa sổ trước nhân với phần còn chồng lên. Cloudflare thử trên 400 triệu request: khoảng 0,003% bị xử sai | Mặc định cho hạn mức người dùng và hạn mức AI theo task |
| Token bucket | Xô đầy dần theo tốc độ cố định, cho phép dồn một đợt bằng dung tích xô | Gọi API ngoài như Zalo, Haravan, Lark: dùng hết burst cho phép nhưng không vượt tốc độ trung bình |
| Leaky bucket | Đẩy ra đều đặn, không cho dồn | Gửi tin Telegram, gửi email hàng loạt |

Mọi bộ đếm giới hạn cần chính xác thì nằm trong Durable Object, không nằm trong KV.

**Giao nhận qua hàng đợi**

- [Cloudflare Queues](https://developers.cloudflare.com/queues/reference/delivery-guarantees/) giao ít nhất một lần, hiếm khi trùng. Mỗi message có mã riêng; consumer dùng mã đó làm khóa chính khi ghi, hoặc làm khóa idempotency khi gọi API ngoài.
- **Back pressure:** hàng đợi đầy quá ngưỡng thì trả HTTP 503 kèm `Retry-After`, phía gọi thử lại theo backoff lũy thừa. Đừng nhận thêm việc khi không làm kịp.
- **Hàng đợi lỗi:** message thất bại quá số lần thử thì chuyển sang hàng đợi lỗi và báo Hub.
- **Thứ tự:** hàng đợi không hứa giữ thứ tự. Việc cần đúng thứ tự theo từng khóa, như các bước của một deal, đi qua Durable Object của khóa đó.

**Ba mẫu giao dịch qua nhiều hệ thống**

- **Outbox.** Ghi dữ liệu nghiệp vụ và một dòng `outbox` trong cùng một `db.batch()` của D1. Một cron hoặc consumer đọc `outbox` và gửi đi, gửi xong đánh dấu. Nhờ vậy không bao giờ có trường hợp đã lưu đơn mà quên báo Zalo, hoặc đã báo Zalo mà đơn chưa lưu.
- **Saga.** Việc nhiều bước qua nhiều hệ thống, ví dụ tạo đơn Haravan, trừ tồn kho nội bộ, gửi Zalo, cập nhật CRM, được chia thành các bước có bước đảo ngược tương ứng. Một bước hỏng thì chạy bước đảo ngược của các bước đã xong. Cloudflare Workflows hoặc n8n giữ trạng thái từng bước.
- **Khóa lạc quan.** Mỗi bản ghi có cột `version`. Lệnh sửa viết `UPDATE ... SET version = version + 1 WHERE id = ? AND version = ?`. Không dòng nào đổi nghĩa là người khác vừa sửa; báo cho người dùng thay vì ghi đè.

## Kiến trúc dữ liệu

Tách hai loại tải ngay từ đầu: dữ liệu giao dịch cần đúng từng dòng và trả lời trong vài mili giây; dữ liệu phân tích quét hàng triệu dòng để ra một con số. Chạy báo cáo trên D1 nghiệp vụ sẽ làm mọi người khác phải chờ, vì mỗi D1 chỉ xử lý từng truy vấn một.

| Loại | Nơi | Cách tổ chức |
| --- | --- | --- |
| Giao dịch | D1, một DB cho mỗi khách khi lớn | Bảng chuẩn hóa, khóa ngoại, index theo cách truy vấn |
| Phân tích gần thời gian thực | Workers Analytics Engine | Điểm sự kiện, index là `system_id` |
| Phân tích lâu dài | R2 theo ngày, giờ; Parquet khi dùng Pipelines | Đọc theo cột bằng DuckDB; chỉ đọc phần ngày cần |
| Chỉ số đã tính | Bảng tổng hợp trong D1 của Hub | Cron tính sẵn, dashboard chỉ đọc |

**12 luật truy vấn D1**

1. Index cho mọi cột trong `WHERE`, `ORDER BY`, `JOIN` hay dùng; index ghép theo thứ tự lọc, ví dụ `(tenant_id, status, updated_at)`.
2. Chạy `EXPLAIN QUERY PLAN` cho truy vấn quan trọng; thấy `SCAN` trên bảng lớn là thiếu index.
3. Phân trang bằng con trỏ: `WHERE (updated_at, id) < (?, ?) ORDER BY updated_at DESC, id DESC LIMIT 50`. Không dùng `OFFSET` vì trang càng sâu càng chậm.
4. Không truy vấn trong vòng lặp. Gộp bằng `IN (...)` hoặc `db.batch()`; một `batch` tính là một truy vấn và chạy trong một giao dịch.
5. Ghi hoặc xóa lớn chia thành đợt khoảng 1.000 dòng.
6. Tối đa 100 tham số mỗi truy vấn, nên `IN` dài phải chia nhỏ.
7. Tiền là số nguyên VNĐ, không dùng số thực.
8. Thời gian là số nguyên mili giây UTC; hiển thị mới đổi sang giờ Việt Nam.
9. Khóa chính dạng ULID hoặc UUIDv7 để sắp theo thời gian, sinh ở phía app.
10. Xóa mềm bằng `deleted_at`, định kỳ chuyển dữ liệu cũ sang R2.
11. Bật read replication khi người dùng ở nhiều nơi; dùng Sessions API với bookmark để người vừa ghi luôn đọc thấy dữ liệu của mình.
12. Mỗi lần đổi schema là một file migration có số thứ tự, chạy được lại nhiều lần.

**Cấu trúc dữ liệu xác suất: chỉ khi đếm chính xác quá đắt**

| Cấu trúc | Trả lời câu hỏi | Đánh đổi |
| --- | --- | --- |
| HyperLogLog | Có bao nhiêu người dùng khác nhau | Sai số khoảng 1,04 chia căn số thanh ghi, bộ nhớ cố định vài KB |
| Bloom filter | Mã này đã gặp chưa | Có thể báo nhầm là đã gặp, không bao giờ báo nhầm là chưa gặp |
| Count-Min Sketch | Khóa nào xuất hiện nhiều nhất | Đếm dư, không đếm thiếu |
| Reservoir sampling | Lấy mẫu đều từ luồng không biết trước độ dài | Mẫu cố định kích thước |

Với quy mô hiện tại của bạn, đếm chính xác trong D1 và Analytics Engine vẫn rẻ và đủ. Chỉ cần tới các cấu trúc này khi một truy vấn đếm vượt vài giây hoặc vượt giới hạn đọc. Bài học từ Swiss Tables vẫn áp dụng ngay: luôn có một bước lọc rẻ trước bước đắt. Ví dụ kiểm vân tay nội dung trước khi gọi AI, kiểm `event_id` trong bộ nhớ trước khi hỏi DB.

## Đồng bộ offline và đồng thuận

Đừng tự cài Raft, Paxos hay khóa phân tán. Etcd, CockroachDB, TiKV phải cài vì họ là cơ sở dữ liệu; bạn xây app trên nền tảng đã giải xong bài đó. Hiểu chúng để biết khi nào cần một người ghi duy nhất, và khi nào được chấp nhận dữ liệu chậm một chút.

**Thay thế đúng cho từng bài toán phân tán**

| Bài toán | Hệ lớn giải bằng | Bạn giải bằng |
| --- | --- | --- |
| Nhiều nơi ghi cùng một dữ liệu | Đồng thuận Raft, Paxos | Một Durable Object cho mỗi khóa: một luồng, lưu trữ nhất quán mạnh |
| Chỉ một nơi được chạy việc định kỳ | Bầu leader | Một Cron Trigger, hoặc alarm của một Durable Object |
| Khóa giữ một tài nguyên | Khóa phân tán có hạn thuê | Durable Object cấp khóa có thời hạn kèm số thứ tự tăng dần; phía ghi từ chối số cũ hơn số đã thấy |
| Đọc ngay thấy dữ liệu mình vừa ghi | Đảm bảo phiên read-your-writes | Sessions API của D1 với bookmark; trả luôn bản vừa ghi từ phản hồi ghi |
| Xếp thứ tự sự kiện từ nhiều máy | Đồng hồ logic Lamport | Số phiên bản tăng dần do server cấp; không tin giờ trên máy người dùng |

**App PWA dùng được khi mất mạng**

Sale đi thị trường, nhân viên kho, nhân viên giao hàng thường mất sóng. Thiết kế để thao tác không mất và không ghi đè nhau:

1. Mọi thao tác ghi vào hàng đợi trên máy trong IndexedDB trước, mỗi thao tác có khóa idempotency sinh trên máy.
2. Có mạng thì gửi theo đúng thứ tự; server bỏ qua khóa đã xử lý.
3. Xung đột giải theo loại dữ liệu: trường đơn giản thì ghi sau cùng thắng theo giờ server; số lượng thì gửi phần tăng giảm chứ không gửi số cuối; trạng thái deal thì kiểm bằng khóa lạc quan và hỏi lại người dùng.
4. Chỉ dùng CRDT như Yjs, Automerge khi nhiều người cùng soạn một văn bản. Ngoài ra, CRDT thêm độ phức tạp mà không đáng.

## Kiểm chứng scale và lộ trình

Tự tin scale nghĩa là đã thấy hệ thống chịu tải bằng số đo, không phải tin rằng nó chịu được. Mỗi app trước khi mở cho nhiều người chạy bốn bài thử tải bằng k6 trên môi trường thử có D1 riêng:

| Bài thử | Cách chạy | Đạt khi |
| --- | --- | --- |
| Tải đều | Gấp 2 lần giờ cao điểm dự kiến, 15 phút | p95 dưới mục tiêu, lỗi dưới 0,1% |
| Đỉnh | Từ 0 lên gấp 5 lần trong 30 giây, như lúc MC mở minigame | Không có lỗi overloaded từ D1 hay Durable Object |
| Ngâm | Tải trung bình trong 4 giờ | Không chạm hạn mức ngày, không tăng dần thời gian phản hồi |
| Tìm trần | Tăng dần tới khi vỡ | Biết con số trần và điểm nghẽn đầu tiên, ghi vào Blueprint |

Trong lúc thử, xem Hub giám sát: p95, p99, tỷ lệ lỗi, lỗi overloaded, hàng đợi đầy. Mỗi quyết định kiến trúc quan trọng ghi một trang ngắn: bối cảnh, phương án, chọn gì, vì sao, đánh đổi gì.

**Lộ trình**

1. **Tuần này:** chuyển app đang chạy thật sang Workers Paid; rà các app hiện có theo 10 luật, ưu tiên app sự kiện như minigame vì có đỉnh tải cao.
2. **Tuần 2:** thư viện dùng chung gồm giới hạn tốc độ sliding window trong Durable Object, outbox, khóa lạc quan, phân trang con trỏ, cache có phiên bản.
3. **Tuần 3:** mẫu k6 cho bốn bài thử, chạy trên một app thật, ghi trần vào Blueprint.
4. **Hằng tháng:** xem lại công suất từng D1 và Durable Object nóng bằng Luật Little, trước khi chúng chạm 50%.

## Nguồn

- [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer)
- [binhnguyennus/awesome-scalability](https://github.com/binhnguyennus/awesome-scalability)
- [theanalyst/awesome-distributed-systems](https://github.com/theanalyst/awesome-distributed-systems)
- [talent-plan/tinykv](https://github.com/talent-plan/tinykv)
- [etcd-io/raft](https://github.com/etcd-io/raft) · [hashicorp/raft](https://github.com/hashicorp/raft)
- [Abseil: Swiss Tables design notes](https://abseil.io/about/design/swisstables) · [facebook/folly](https://github.com/facebook/folly)
- [TheAlgorithms](https://github.com/TheAlgorithms)
- [Cloudflare KV: cách KV hoạt động](https://developers.cloudflare.com/kv/concepts/how-kv-works/)
- [Cloudflare Durable Objects: khái niệm](https://developers.cloudflare.com/durable-objects/concepts/what-are-durable-objects/) · [giới hạn](https://developers.cloudflare.com/durable-objects/platform/limits/)
- [Cloudflare D1: giới hạn](https://developers.cloudflare.com/d1/platform/limits/) · [read replication](https://developers.cloudflare.com/d1/best-practices/read-replication/)
- [Cloudflare Queues: đảm bảo giao nhận](https://developers.cloudflare.com/queues/reference/delivery-guarantees/)
- [Cloudflare Workers: giới hạn](https://developers.cloudflare.com/workers/platform/limits/)
- [Cloudflare blog: đếm cực nhiều thứ khác nhau](https://blog.cloudflare.com/counting-things-a-lot-of-different-things/)
- Tài liệu liên quan: [Khung quản trị rủi ro](https://claude.ai/artifact/2xUwgRhPnGJSjgksnYhiY2) · [Đo lường hành vi](https://claude.ai/artifact/Q4n1SYYRTL79cvcrxpBMNX) · [API AI miễn phí](https://claude.ai/artifact/WiBMWqzJ5g2hbYAfiwJdCp)
