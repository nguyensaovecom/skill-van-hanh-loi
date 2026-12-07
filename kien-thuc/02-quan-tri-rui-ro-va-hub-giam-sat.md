# Khung quản trị rủi ro hệ thống: AI, API và automation

Cập nhật: 21/11/2026 · Nguồn gốc: Docs https://claude.ai/artifact/2xUwgRhPnGJSjgksnYhiY2  
Dùng cho skill: kien-truc-he-thong-van-hanh, build-app-van-hanh

## Kết luận

Rủi ro quá lượt AI không đến từ tính toán sai, mà từ việc gắn AI vào một thao tác người dùng lặp lại tùy ý. Cách chữa gốc là AI chỉ chạy khi dữ liệu có thay đổi thật, chạy một lần cho đợt thay đổi cuối cùng, và mọi lần gọi đều bị giới hạn ở nhiều tầng. Với ví dụ lưu sản phẩm: 20 lần bấm lưu trong 2 phút chỉ được phép sinh tối đa 1 lượt AI, và 0 lượt nếu chỉ sửa giá hay tồn kho.

Sáu lớp phòng thủ, lớp nào cũng phải có:

1. **Thao tác có kỷ luật.** AI gắn vào thay đổi có ý nghĩa, không gắn vào nút lưu. So vân tay nội dung, chờ người dùng ngừng tay, gộp các yêu cầu trùng.
2. **Hạn mức nhiều tầng.** Theo người dùng, theo bản ghi, theo task, theo hệ thống, và trần chi phí theo ngày.
3. **AI Gateway nhiều làn.** Sổ hạn mức chuyển làn trước khi hết lượt, ngắt mạch khi nhà cung cấp lỗi, tự thử lại khi hồi phục.
4. **Quy trình không đứng.** Mọi việc AI không gấp đi qua hàng chờ, có timeout, chỉ thử lại ở một tầng, có hàng chờ lỗi. AI hỏng thì lùi về luồng người làm, không chặn nghiệp vụ.
5. **Đo lường.** Mỗi lần gọi AI và API bên ngoài ghi một dòng; mỗi hệ thống có chỉ số sức khoẻ và ngưỡng SLO.
6. **Giám sát và phản ứng.** Mọi hệ thống đổ về một Hub giám sát, Hub cảnh báo qua Telegram theo mức độ, có runbook và công tắc tắt khẩn.

Hai thứ bắt buộc cho mọi hệ thống bạn xây, dù chạy cho khách hay cho chính bạn:

- **Bảng đo theo chuẩn chung:** `ai_calls`, `api_calls`, `health_checks` có cùng cấu trúc ở mọi dự án, để một Hub đọc được tất cả.
- **Gửi về Hub giám sát tập trung:** mỗi hệ thống có mã định danh, token ghi riêng, đẩy sự kiện và chỉ số về Hub; Hub là nơi duy nhất gửi cảnh báo.

## Nguyên tắc từ chuẩn quốc tế

Khung này ghép 6 nguồn chuẩn: NIST cho cách tổ chức quản trị rủi ro, OWASP cho rủi ro API và AI, Google SRE cho đo lường và cảnh báo, AWS cho thiết kế chịu lỗi khi gọi ra ngoài. Mỗi chuẩn được dịch thành luật cụ thể trong hệ của bạn.

| Chuẩn | Điểm cốt lõi | Luật áp vào hệ của bạn |
| --- | --- | --- |
| [NIST CSF 2.0](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1299.pdf), 2/2024 | 6 chức năng: Govern, Identify, Protect, Detect, Respond, Recover | Govern: mỗi hệ thống có chủ sở hữu và sổ rủi ro. Identify: Hub giữ danh mục hệ thống, API, model, key. Protect: hạn mức và gateway. Detect: bảng đo và cảnh báo. Respond: runbook. Recover: lùi về luồng người làm, chạy bù hàng chờ |
| [NIST AI 600-1](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), 7/2024 | Hồ sơ rủi ro cho AI tạo sinh, đi kèm AI RMF với 4 chức năng Govern, Map, Measure, Manage | Model nào vào production phải qua bộ ví dụ kiểm; theo dõi liên tục tỷ lệ sai và bị sửa; ghi lại sự cố AI |
| [OWASP API4:2023](https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption/) Tiêu thụ tài nguyên không giới hạn | Đặt trần chi tiêu cho mọi nhà cung cấp bên thứ ba, không đặt được thì bật cảnh báo hóa đơn; rate limit theo client và theo từng thao tác; giới hạn kích thước đầu vào | Mỗi task AI có trần chi phí ngày; rate limit theo người dùng và theo bản ghi; cắt đầu vào quá dài trước khi gửi |
| [OWASP LLM10:2025](https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/) Tiêu thụ không giới hạn | Denial of Wallet: lượng gọi lớn đẩy chi phí trả theo lượt; chống bằng quota theo người dùng, timeout, giảm chất lượng có kiểm soát khi tải cao, giới hạn hàng chờ, giám sát bất thường | Đúng kịch bản bấm lưu liên tục của bạn, chỉ khác là do vô tình. Cùng bộ cơ chế chặn được cả hai |
| [Google SRE: cảnh báo theo SLO](https://sre.google/workbook/alerting-on-slos/) | Cảnh báo theo tốc độ đốt ngân sách lỗi, ghép cửa sổ dài và ngắn: 14,4 lần trong 1 giờ và 5 phút thì báo ngay; 6 lần trong 6 giờ và 30 phút thì báo ngay; 1 lần trong 3 ngày và 6 giờ thì mở việc | Cảnh báo Telegram theo mức độ thay vì theo từng lỗi lẻ; ít tin nhưng tin nào cũng cần hành động |
| [AWS: timeout, retry, backoff, jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter) | Timeout cho mọi lời gọi ra ngoài; chỉ thử lại ở một tầng; backoff lũy thừa có trần và có jitter; API có tác động phải idempotent; token bucket giới hạn số lần thử lại | Chỉ AI Gateway được thử lại, n8n và app không tự thử lại; mọi job có khóa idempotency |

Thêm hai mẫu thiết kế chịu lỗi kinh điển trong ngành phần mềm: **ngắt mạch**, có 3 trạng thái đóng, mở và nửa mở để ngừng gọi vào dịch vụ đang hỏng; và **vách ngăn**, tách hạn mức riêng cho từng task để một task hỏng không kéo sập task khác.

## Sổ đăng ký rủi ro

14 rủi ro dưới đây áp cho mọi hệ thống có AI, API ngoài hoặc automation. Nguy hiểm nhất và hay bị bỏ sót nhất là R4, vòng lặp tự kích hoạt: AI ghi kết quả vào bản ghi, việc ghi đó lại kích hoạt AI, và hạn mức cả ngày có thể hết trong vài phút. Mỗi dự án sao bảng này vào Blueprint, bỏ dòng không áp dụng và ghi người sở hữu.

| Mã | Rủi ro | Dấu hiệu sớm | Cơ chế chặn | Ngưỡng cảnh báo |
| --- | --- | --- | --- | --- |
| R1 | Người dùng lưu lặp, mỗi lần lưu sinh một lượt AI | Nhiều lượt AI trên cùng bản ghi | Vân tay nội dung, chờ ngừng tay, gộp yêu cầu, thời gian nghỉ theo bản ghi | Quá 3 lượt AI trên một bản ghi trong 1 giờ |
| R2 | Hết hạn mức nhà cung cấp | Phần trăm hạn mức ngày đã dùng | Sổ hạn mức, chuyển làn trước khi hết | 80% vàng, 95% đỏ |
| R3 | Nhà cung cấp lỗi hoặc chậm | Tỷ lệ lỗi, thời gian p95 tăng | Timeout, ngắt mạch, làn dự phòng | Lỗi quá 20% trong 5 phút thì mở mạch |
| R4 | Vòng lặp tự kích hoạt giữa AI và automation | Một bản ghi đổi liên tục không có người | Trường do AI ghi không nằm trong vân tay; mỗi thay đổi ghi nguồn là người hay hệ thống; hệ thống ghi không kích hoạt AI; giới hạn độ sâu chuỗi sự kiện | Quá 5 sự kiện trên một bản ghi trong 1 phút: đỏ, tự tắt task |
| R5 | Thử lại dồn dập nhân tải lên | Số lần thử lại trên mỗi lần gọi tăng | Chỉ Gateway thử lại; backoff có trần và jitter; token bucket cho thử lại | Thử lại quá 10% số lượt gọi |
| R6 | Quy trình đứng vì bước AI treo | Job nằm ở trạng thái đang xử lý quá lâu | Timeout, hàng chờ, hàng chờ lỗi, cron canh job quá hạn, lùi về người làm | Job quá 15 phút hoặc hàng chờ lỗi có việc mới |
| R7 | Đầu ra AI sai định dạng hoặc sai nội dung | Tỷ lệ JSON hỏng, tỷ lệ bị người sửa tăng | Kiểm schema, `needs_human`, bậc 2 trước bậc 3 | JSON hỏng quá 5%; tỷ lệ bị sửa tăng gấp đôi trong tuần |
| R8 | Nhà cung cấp đổi hoặc gỡ model, đổi chính sách free | Lỗi model không tồn tại, độ đúng giảm | Ghim tên model, làn dự phòng khác nhà cung cấp, rà hạn mức hằng tháng | Ngay lần lỗi đầu tiên |
| R9 | Lộ key hoặc bị dùng trộm | Chi phí hoặc lượt gọi tăng ngoài giờ, nguồn gọi lạ | Key chỉ ở secret, token riêng từng nơi gọi, trần chi tiêu, xoay key định kỳ | Lượt gọi gấp 3 lần trung bình cùng giờ tuần trước |
| R10 | Prompt injection từ nội dung khách gửi | Đầu ra có ý định lạ, trường ngoài schema | Tách chỉ dẫn và dữ liệu, model không có công cụ, chỉ trả JSON | Mọi lần schema bắt được trường lạ |
| R11 | Dữ liệu cá nhân đi làn có quyền train | Gateway ghi lần chặn | Phân lớp dữ liệu theo task, che dữ liệu, chặn cứng tại Gateway | Mọi lần chặn: ghi nhận, xem trong bản tin tuần |
| R12 | Sự kiện đến trùng từ webhook Zalo, Lark, sàn | Hai job giống nhau cho cùng sự kiện | Khóa idempotency theo mã sự kiện gốc | Trùng quá 2% |
| R13 | Chính hệ giám sát im lặng | Không còn số liệu hoặc tin về | Nhịp tim từ mỗi hệ thống; một điểm kiểm tra bên ngoài canh chính Hub | Mất nhịp tim 15 phút |
| R14 | Bão cảnh báo làm người trực bỏ qua tin thật | Quá nhiều tin trong nhóm trực | Gộp theo khóa, chống trùng, cảnh báo theo tốc độ đốt ngân sách lỗi | Quá 10 tin một giờ trong một nhóm |

Các ngưỡng là điểm khởi đầu. Sau 2 tuần chạy, chỉnh lại theo số liệu thật trong Hub.

## Chặn quá tải từ hành vi người dùng

Gắn AI vào thay đổi có ý nghĩa, không gắn vào nút Lưu. Việc lưu luôn chạy ngay; AI chạy sau, một lần, cho trạng thái cuối cùng của bản ghi.

> [Sơ đồ xem ở bản Docs https://claude.ai/artifact/2xUwgRhPnGJSjgksnYhiY2: Luồng lưu sản phẩm · 3 cửa chặn trước khi gọi AI]

Một lượt AI chỉ sinh ra khi qua đủ ba cửa: nội dung thật sự đổi, người đổi chứ không phải hệ thống, và còn hạn mức. Giữa cửa hai và cửa ba là bước chờ người dùng ngừng tay, nên 20 lần lưu liên tiếp chỉ còn một lịch.

Các cơ chế trong thao tác, áp cho mọi luồng có AI hoặc API tính lượt:

- **Vân tay nội dung.** Hash các trường mà AI thật sự đọc, ví dụ tên, mô tả gốc, thuộc tính. Không gồm giá, tồn kho, ngày sửa hay trường do AI ghi. Vân tay trùng lần AI trước thì bỏ qua.
- **Chờ ngừng tay.** Mỗi bản ghi có một lịch 60 giây, dùng alarm của Durable Object theo từng bản ghi. Lần lưu mới đặt lại lịch.
- **Gộp yêu cầu.** Một bản ghi tại một thời điểm có tối đa một job đang chờ; job mới thay job cũ, không xếp thêm.
- **Thời gian nghỉ theo bản ghi.** Sau mỗi lượt AI, bản ghi đó nghỉ 10 phút. Thay đổi trong lúc nghỉ chỉ cập nhật vân tay, hết giờ nghỉ mới chạy một lần.
- **Hạn mức nhiều tầng, tách riêng từng task.** Mỗi người dùng có số lượt mỗi giờ, mỗi task có phần hạn mức ngày dành riêng, toàn hệ thống có trần. Đếm bằng Durable Object khi cần chính xác. [Rate Limiting binding của Cloudflare](https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/) chỉ đếm gần đúng và đếm riêng từng vùng, nên chỉ dùng để chặn thô.
- **Việc tốn thì cho người dùng bấm.** Viết mô tả dài, dịch, tạo ảnh dùng nút Tạo bằng AI thay vì tự chạy khi lưu.
- **Thao tác hàng loạt phải báo trước số lượt.** Ví dụ import 500 SKU hiện: thao tác này dùng khoảng 480 lượt AI, hôm nay còn 900 lượt, chạy ngay hay chạy đêm nay. Phải bấm xác nhận.
- **Giao diện không khiến người dùng bấm lại.** Nút Lưu khóa khi đang lưu; hiện Đã lưu lúc 10:42; nháp tự lưu trên máy; dòng trạng thái AI sẽ cập nhật mô tả sau 1 phút. Người dùng bấm lưu liên tục vì không chắc đã lưu, nên chữa tận gốc ở giao diện.
- **Mỗi thay đổi ghi nguồn.** Trường `actor_type` cho biết người hay hệ thống ghi. Hệ thống ghi thì không kích hoạt AI. Chuỗi sự kiện tự động sâu tối đa 3 bước.

Áp cùng tư duy cho API tính lượt khác như gửi tin Zalo ZBS, đồng bộ sàn, gọi Haravan: thay đổi thật, gộp, nghỉ, hạn mức.

## Cơ chế AI dự phòng tự chuyển

Mỗi task có một chuỗi làn đã kiểm trước. Gateway chuyển làn theo hai cách: chuyển sớm khi dự báo sắp hết hạn mức, và chuyển ngay khi làn lỗi nhờ ngắt mạch. Người dùng không phải chờ một lần gọi hỏng mới được chuyển.

> [Sơ đồ xem ở bản Docs https://claude.ai/artifact/2xUwgRhPnGJSjgksnYhiY2: Ngắt mạch · 3 trạng thái, 4 đường chuyển]

Mỗi làn AI và mỗi API ngoài có một ngắt mạch riêng, lưu trong Durable Object để mọi request thấy cùng một trạng thái. Giờ chờ lấy từ `Retry-After` nếu nhà cung cấp trả về; nếu không thì 60 giây, gấp đôi sau mỗi lần thử lỗi, tối đa 30 phút, có cộng ngẫu nhiên vài giây để các hệ thống không cùng thử lại một lúc.

Luật chọn làn cho mỗi lần gọi, theo thứ tự:

1. **Lọc theo lớp dữ liệu.** Task có dữ liệu cá nhân thì bỏ mọi làn có quyền train, kể cả khi đang thiếu làn.
2. **Bỏ làn đang mở mạch.**
3. **Bỏ làn dự báo sẽ hết trước giờ reset.** Dự báo bằng số đã dùng cộng tốc độ 15 phút gần nhất nhân thời gian còn lại tới reset. Vượt 95% thì giữ phần còn lại cho task gấp và chuyển task không gấp sang làn khác.
4. **Xếp theo thứ tự trong hợp đồng task.** Làn có điểm sức khỏe dưới 60 bị đẩy xuống cuối.
5. **Hai làn đầu khác nhà cung cấp**, để một nhà cung cấp sập không kéo theo cả làn dự phòng.
6. **Giữ làn ổn định trong một lô.** Một đợt viết mô tả 500 SKU chạy cùng một làn để giọng văn đồng nhất, trừ khi làn đó mở mạch.
7. **Hết làn thì không im lặng.** Việc gấp trả `needs_human`, việc không gấp vào hàng chờ, Hub nhận sự kiện và báo P1.

Làn dự phòng chỉ có ích khi nó cho kết quả dùng được. Vì vậy mọi làn trong chuỗi phải qua cùng bộ ví dụ kiểm trước khi được thêm vào. Mỗi làn được có prompt riêng nếu cần, nhưng đầu ra luôn chuẩn hóa về cùng một schema, để n8n và app không biết đã có lần chuyển làn.

## Bảng đo lượt dùng và chất lượng kết nối

Mọi hệ thống dùng cùng một hợp đồng đo lường gồm 6 bảng, cùng tên cột, để Hub gộp được mà không phải viết lại cho từng dự án. Mỗi dòng mang `system_id` cho biết hệ thống nào, và `tenant_id` cho biết đang chạy cho đơn vị nào.

```sql
-- 1. Mỗi lần gọi AI (ghi tại AI Gateway)
ai_calls(trace_id, system_id, tenant_id, task, entity_id, actor_type, -- actor_type: user | system
  prompt_version, provider, model, lane_index, data_class,
  input_tokens, output_tokens, latency_ms, cost_usd,
  status,        -- ok | fallback | invalid | human | queued | blocked | deduped
  reason, retries, human_edited, created_at)

-- 2. Mỗi lần gọi API bên ngoài: Zalo, Lark, Haravan, sàn, Telegram
api_calls(trace_id, system_id, tenant_id, provider, endpoint, method,
  status_code, latency_ms, retries, error_code,
  ratelimit_remaining, ratelimit_reset_at, created_at)

-- 3. Kiểm tra chủ động mỗi 5 phút tới từng đầu nối
health_checks(system_id, target, ok, latency_ms, detail, checked_at)

-- 4. Ảnh chụp hạn mức từng làn
quota_snapshots(system_id, provider, lane, window, used, quota_limit, pct, reset_at, taken_at)

-- 5. Trạng thái job trong hàng chờ
jobs(job_id, system_id, task, entity_id, idempotency_key,
  status,        -- queued | running | done | failed | dead
  attempts, last_error, created_at, started_at, finished_at)

-- 6. Nhịp tim mỗi 5 phút
heartbeats(system_id, version, env, sent_at)
```

Không lưu nguyên văn đầu vào và đầu ra có dữ liệu cá nhân trong các bảng này. Chỉ lưu mã, số đếm và lý do.

**Điểm sức khỏe kết nối**, tính cho từng làn AI và từng API ngoài trên cửa sổ 15 phút. Gateway dùng điểm này để chọn làn, Hub dùng để cảnh báo:

```latex
\text{Điểm} = 60 \cdot \text{tỷ lệ thành công} + 25 \cdot \text{điểm tốc độ} + 15 \cdot (1 - \text{tỷ lệ hạn mức đã dùng})
```

Điểm tốc độ bằng 1 khi p95 không vượt mục tiêu, giảm dần về 0 khi p95 gấp 3 lần mục tiêu. Từ 80 trở lên là khỏe, 60 tới 79 là yếu, dưới 60 thì Gateway hạ ưu tiên làn đó.

| Chỉ số | Cách tính | Mục tiêu | Cảnh báo |
| --- | --- | --- | --- |
| Tỷ lệ việc AI hoàn thành | (ok + fallback) / tổng lượt, trong 1 giờ | Từ 99% | Dưới 97% |
| Tỷ lệ phải dùng làn dự phòng | fallback / tổng | Dưới 10% | Trên 25%, làn chính đang yếu |
| JSON hợp lệ ngay lần đầu | invalid / tổng | Từ 98% | Dưới 95% |
| Tỷ lệ bị người sửa | human_edited / lượt có duyệt, theo tuần | Dưới 10% | Tăng gấp đôi so với tuần trước |
| Thời gian p95 việc có người chờ | từ ai_calls | Dưới 3 giây | Trên 8 giây trong 15 phút |
| Hạn mức đã dùng mỗi làn | quota_snapshots.pct | Dưới 80% | 80% vàng, 95% đỏ |
| Lượt AI trên mỗi bản ghi | đếm theo entity_id, 1 giờ | Tối đa 3 | Trên 3 |
| Tỷ lệ bị gộp trùng | deduped / tổng yêu cầu | Chỉ để theo dõi | Tăng đột biến: có hành vi hoặc vòng lặp mới |
| Chi phí AI mỗi ngày | tổng cost_usd | Dưới trần | 80% trần |
| Job quá hạn và job chết | jobs | 0 | Từ 1 |
| API ngoài thành công | 2xx / tổng, theo nhà cung cấp | Từ 99,5% | Dưới 98% |
| Hạn mức còn lại của API ngoài | ratelimit_remaining | Trên 20% | Dưới 20% |
| Nhịp tim | heartbeats | Đủ mỗi 5 phút | Mất 15 phút |

## Hub giám sát tập trung

Hub là một hệ thống riêng trên Cloudflare, tách khỏi mọi app nó giám sát, để một app sập không kéo theo khả năng phát hiện sự cố. Mỗi hệ thống bạn xây, cho khách hay cho chính bạn, đều gửi về đây.

> [Sơ đồ xem ở bản Docs https://claude.ai/artifact/2xUwgRhPnGJSjgksnYhiY2: Hub giám sát · 4 nguồn, 2 kho, 1 bộ luật, 3 đầu ra]

Dữ liệu đi một chiều từ trên xuống. App không gửi Telegram, không tự quyết định cảnh báo; nó chỉ ghi số và đọc công tắc tắt khẩn.

- **Danh mục hệ thống.** Mỗi hệ thống có `system_id`, tên, khách hàng, chủ sở hữu, môi trường, danh sách API, model và tên key cùng ngày xoay vòng, SLO, runbook, topic Telegram. Không lưu giá trị key.
- **Cách gửi.** App gọi `POST /ingest` theo lô tối đa 100 sự kiện, gửi nền bằng `ctx.waitUntil` để không làm chậm người dùng. Hub lỗi thì app giữ cục bộ và gửi bù. n8n dùng Error Workflow để gửi lỗi; Lark dùng bước webhook.
- **Hai kho.** [Workers Analytics Engine](https://developers.cloudflare.com/analytics/analytics-engine/limits/) giữ điểm đo thô 3 tháng, mỗi điểm tối đa 20 trường chữ và 20 trường số, mỗi lần chạy Worker tối đa 250 điểm. D1 giữ số gộp theo giờ lâu dài, sự cố và hậu kiểm.
- **Tách khách.** Mọi dòng có `tenant_id`. Bạn thấy tất cả; khách chỉ thấy phần của họ qua bot và báo cáo riêng.
- **Canh chính Hub.** Một điểm bên ngoài, ví dụ workflow lịch của n8n, gọi `/health` của Hub mỗi 5 phút. Hub im lặng thì điểm này báo bằng bot dự phòng.
- **Công tắc tắt khẩn.** Hub ghi cờ vào KV của từng hệ thống qua API quản trị có token riêng. App đọc cờ trước mỗi lần gọi AI.
- **Biến Hub thành dịch vụ.** Cùng một Hub phục vụ mọi khách, bạn có thể đưa vào gói bàn giao như một cam kết giám sát và báo cáo vận hành hằng tháng.

## Cảnh báo qua Telegram bot

Chỉ Hub được gửi cảnh báo, từng app không tự gửi. Nhờ vậy mọi tin đều đã qua gộp, chống trùng và định tuyến, và không app nào làm bot bị Telegram chặn. Theo [Telegram](https://core.telegram.org/bots/faq), bot gửi vào một nhóm tối đa 20 tin mỗi phút, một cuộc chat nên dưới 1 tin mỗi giây, vượt thì nhận lỗi 429. Vì vậy Hub có hàng chờ gửi riêng, giữ dưới 15 tin mỗi phút cho mỗi nhóm.

**Cấu trúc bot và nhóm**

- **Một bot cảnh báo chính cho bạn**, gửi vào một supergroup có bật Topics: mỗi hệ thống một topic, thêm topic Trực sự cố cho tin đỏ và topic Bản tin. Bot gửi vào đúng topic bằng `message_thread_id`, nên không cần tạo nhiều nhóm.
- **Mỗi khách hàng một bot riêng** khi khách cần nhận cảnh báo về hệ thống của họ. Tin gửi khách là bản rút gọn, không lộ chi tiết kỹ thuật hay dữ liệu khách khác. Thu hồi được riêng khi dừng hợp đồng.
- **Bot thứ hai để dự phòng**, dùng chung nhóm. Bot chính lỗi thì tin đỏ đi qua bot dự phòng.

| Mức | Khi nào | Gửi thế nào | Ai phải làm gì |
| --- | --- | --- | --- |
| P1 Đỏ | Hết mọi làn AI của một task; vòng lặp tự kích hoạt; mất nhịp tim; chi phí vượt trần; job chết có việc của khách; đốt ngân sách lỗi 14,4 lần trong 1 giờ | Gửi ngay vào topic Trực sự cố và tin riêng cho người trực; nhắc lại sau 15 phút nếu chưa ai bấm Đã nhận | Mở runbook, xử lý trong 30 phút |
| P2 Vàng | Hạn mức 80%; làn chính ngắt mạch nhưng làn dự phòng vẫn chạy; JSON hỏng vượt ngưỡng; job quá hạn; đốt ngân sách lỗi 6 lần trong 6 giờ | Gửi vào topic của hệ thống, gộp theo cửa sổ 15 phút | Xử lý trong ngày |
| P3 Theo dõi | Đốt ngân sách lỗi chậm; tỷ lệ bị sửa tăng; lần chặn dữ liệu cá nhân; model sắp bị gỡ | Không gửi lẻ, gom vào bản tin | Xem trong bản tin tuần |
| Bản tin | 8:00 mỗi sáng và sáng thứ Hai | Một tin tóm tắt cho tất cả hệ thống | Đọc trong 1 phút |

**Luật chống bão tin**

- Mỗi cảnh báo có khóa chống trùng là `system_id + luật + đối tượng`. Trong lúc sự cố còn mở, lần lặp chỉ tăng bộ đếm trong Hub, không gửi tin mới.
- Sự cố hết thì gửi một tin Đã hồi phục, kèm thời gian kéo dài và số việc bị ảnh hưởng.
- Nhiều cảnh báo cùng gốc thì gộp thành một. Ví dụ Groq hỏng làm 4 task chuyển làn thì chỉ báo một tin về Groq.

**Mẫu tin P1**

```
🔴 P1 · NEC MiniCRM · lead-intake
Hết mọi làn AI từ 10:42 (12 phút)
Ảnh hưởng: 37 tin nhắn chờ, đã chuyển sang luồng người làm
Nguyên nhân Hub thấy: Workers AI 100% hạn mức, Groq mở mạch (429)
Runbook: RB-02 Hết hạn mức AI
[Đã nhận] [Tắt task] [Xem trên Hub]
```

**An toàn cho bot**

- Nút Tắt task chỉ nhận từ danh sách Telegram user ID được phép, phải xác nhận lần hai, và mọi thao tác đều ghi log.
- Webhook của bot đặt `secret_token` và Hub kiểm header đó trước khi xử lý.
- Token bot nằm trong secret của Hub. Tin cảnh báo không chứa dữ liệu cá nhân, chỉ mã và số đếm.

## Runbook sự cố và diễn tập

Mỗi cảnh báo P1 phải chỉ tới một runbook, để người trực làm theo bước thay vì tự nghĩ lúc áp lực. Nguyên tắc chung: dừng thiệt hại trước, tìm nguyên nhân sau, và luôn giữ nghiệp vụ chạy bằng luồng người làm.

| Mã | Tình huống | Dừng thiệt hại | Khôi phục |
| --- | --- | --- | --- |
| RB-01 | Vòng lặp tự kích hoạt | Hub đã tự tắt task; kiểm lại công tắc trong KV | Tìm trường gây vòng lặp qua chuỗi `trace_id`; loại trường đó khỏi vân tay; thêm test; bật lại ở bậc 2 |
| RB-02 | Hết hạn mức AI mọi làn | Việc không gấp vào hàng chờ; việc gấp chuyển người; cân nhắc bật làn trả phí có trần | Xem bảng `ai_calls` theo `entity_id` và `actor_type` để biết lượt đi đâu; siết hạn mức chỗ rò rỉ; chạy bù hàng chờ sau giờ reset |
| RB-03 | Một nhà cung cấp sập hoặc đổi model | Ngắt mạch đã tự mở; xác nhận làn dự phòng đang đạt chất lượng | Model bị gỡ thì chọn model thay, chạy bộ ví dụ kiểm, sửa bảng hợp đồng task |
| RB-04 | Chi phí hoặc lượt gọi tăng bất thường, nghi lộ key | Thu hồi và cấp lại key, thu hồi service token của nơi gọi lạ | So nguồn gọi trong log; tìm chỗ lộ; ghi sự cố và báo khách nếu ảnh hưởng tới họ |
| RB-05 | Job chết hoặc quá hạn | Chuyển việc đang kẹt cho người | Đọc `last_error`; sửa; chạy lại từ hàng chờ lỗi nhờ khóa idempotency, không tạo trùng |
| RB-06 | Mất nhịp tim của một hệ thống hoặc của Hub | Mở trang health của hệ thống; báo người dùng chính nếu đang ngừng | Xem log deploy gần nhất; quay về bản trước nếu lỗi do bản mới |

Sau mỗi P1, viết một trang hậu kiểm không đổ lỗi cho ai: chuyện gì xảy ra, phát hiện sau bao lâu, xử lý mất bao lâu, gốc là gì, đổi gì để không lặp lại. Lưu trong Hub, liên kết với sự cố.

**Diễn tập mỗi tháng một lần**, trên môi trường thử, mỗi lần một kịch bản:

- [ ] Bấm lưu cùng một sản phẩm 50 lần trong 1 phút: kỳ vọng tối đa 1 lượt AI
- [ ] Đổi key Groq thành key sai: kỳ vọng ngắt mạch mở, task chạy tiếp trên làn khác, có tin P2
- [ ] Đặt hạn mức giả về 0 cho mọi làn: kỳ vọng việc vào hàng chờ, tin P1, nghiệp vụ không đứng
- [ ] Tạo vòng lặp cố ý: kỳ vọng Hub tự tắt task trong 1 phút
- [ ] Tắt gửi nhịp tim của một app: kỳ vọng tin P1 sau 15 phút
- [ ] Gửi tin nhắn chứa câu ra lệnh cho AI: kỳ vọng schema giữ nguyên, không có hành động lạ

## Lộ trình triển khai

Dựng Hub trước, rồi nối từng hệ thống vào, bắt đầu từ hệ đang chạy thật có AI hoặc có API ngoài. Mỗi bước tự đứng được, dừng ở đâu cũng đã có lợi.

1. **Tuần 1: Hub tối thiểu.** Worker nhận sự kiện, D1 lưu số liệu gộp, bộ luật cảnh báo cho nhịp tim, hạn mức và vòng lặp, bot Telegram gửi vào supergroup có Topics, bản tin 8:00.
2. **Tuần 1: Thư viện đo dùng chung.** Một gói nhỏ cho Workers có sẵn `recordAiCall`, `recordApiCall`, `heartbeat`, `guardAiTrigger`. Dự án mới chỉ cần cài gói này và đặt `system_id`.
3. **Tuần 2: Nối hệ thống đầu tiên.** Chọn hệ có AI hoặc có nút lưu hay bị bấm lặp. Áp cơ chế chặn quá tải và đo trước sau: số lượt AI trên mỗi bản ghi giảm bao nhiêu.
4. **Tuần 2: Workflow n8n.** Mỗi workflow quan trọng có nhánh Error Workflow gửi sự kiện lỗi về Hub, và gửi nhịp tim khi chạy theo lịch.
5. **Tuần 3: Ngắt mạch và chuyển làn trong AI Gateway**, dùng điểm sức khỏe kết nối để chọn làn.
6. **Tuần 4: Diễn tập lần đầu** với 6 kịch bản ở mục trên, chỉnh ngưỡng theo số liệu thật.
7. **Từ tháng 2:** nối dần các hệ còn lại; hệ cho khách thêm bot riêng của khách; diễn tập mỗi tháng.

Khi bạn muốn bắt tay vào, mình có thể viết sẵn Hub và thư viện đo dùng chung trên Cloudflare theo đúng thiết kế này.

## Nguồn

- [NIST CSF 2.0, Resource and Overview Guide](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1299.pdf)
- [NIST AI 600-1, Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
- [OWASP API4:2023 Unrestricted Resource Consumption](https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption/)
- [OWASP LLM10:2025 Unbounded Consumption](https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/)
- [Google SRE Workbook: Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)
- [AWS: Timeouts, retries and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter)
- [Telegram Bots FAQ: giới hạn gửi tin](https://core.telegram.org/bots/faq)
- [Cloudflare Workers: Rate Limiting binding](https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/)
- [Cloudflare Workers Analytics Engine: giới hạn](https://developers.cloudflare.com/analytics/analytics-engine/limits/)
- Tài liệu liên quan: [API AI miễn phí: đánh giá và kiến trúc tích hợp](https://claude.ai/artifact/WiBMWqzJ5g2hbYAfiwJdCp)
