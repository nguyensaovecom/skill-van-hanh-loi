---
name: "build-app-van-hanh"
description: "Năng lực build app và hệ thống vận hành từ Build Brief tới chạy thật cho Sao. Dùng BẤT CỨ KHI NÀO Sao nói build app, code app, dựng web app, dashboard, giao diện, PWA, MiniCRM, tool nội bộ, setup Claude Code, setup repo, skill Matt Pocock, hệ agent, AI Gateway, nối model AI miễn phí như Gemini, Groq, Workers AI, chống quá lượt AI, Hub giám sát, cảnh báo Telegram, gắn tracking hành vi, tối ưu truy vấn, load test, scale, MCP, CLI, API, trang hướng dẫn sử dụng, tiếp tục một dự án app đang dở, sửa lỗi app trên điện thoại, phát hành hoặc cập nhật app Android, iPhone, kiểm thử UX UI, stress test bảo mật, kể cả khi không nói chữ build. Skill lo quy trình build theo lát cắt dọc có test, giao diện có cá tính, agent trên Claude, cổng AI nhiều làn, mẫu code scale trên Cloudflare, cổng kết nối, trang hướng dẫn, tracking và giám sát về một Hub. Luôn nạp cùng kien-truc-he-thong-van-hanh và do-luong-hanh-vi, và gọi kiem-tra-repo trước khi cài bất kỳ repo nào."
---

> **Bộ skill lõi, luôn đọc cùng nhau.** Skill này thuộc bộ 5 skill lõi: `kien-truc-he-thong-van-hanh`, `build-app-van-hanh`, `do-luong-hanh-vi` (Hubdata), `bao-mat-stress-test` (cùng repo `skill-van-hanh-loi`) và `he-thiet-ke-giao-dien` (repo `skill-nghien-cuu-ads-giao-dien`). Khi được gọi, đọc luôn `SKILL.md` của cả bộ trước khi làm.
> **Dự án mới hoặc phân hệ mới:** đọc ngay từ đầu `build-app-van-hanh/references/bai-hoc-thuc-chien.md` (kinh nghiệm thực chiến từ các app đã làm) và `build-app-van-hanh/references/quy-trinh-build.md`, rồi mới thiết kế.

# Build app vận hành

## Vai của skill

`kien-truc-he-thong-van-hanh` trả lời xây cái gì và vì sao, kết thúc bằng Build Brief. Skill này trả lời xây như thế nào, từ Build Brief tới hệ thống chạy thật và có người trông coi.

Không có Build Brief thì không code. Nếu Sao muốn build ngay một thứ nhỏ, vẫn viết bản Build Brief rút gọn nửa trang: ai dùng, để làm gì, thực thể, luật chính, thế nào là xong. Nếu việc đủ lớn, nạp `kien-truc-he-thong-van-hanh` và làm phần kiến trúc trước.

## Nguyên tắc build

1. **Lát cắt dọc trước, bề ngang sau.** Mỗi lần giao một luồng chạy được từ giao diện tới dữ liệu, dù hẹp. Không dựng xong toàn bộ database rồi mới làm giao diện.
2. **Test đi trước code ở phần luật nghiệp vụ.** Máy trạng thái, tính tiền, phân quyền, chống trùng phải có test tự động. Giao diện thì kiểm bằng mắt và bằng kịch bản nghiệm thu.
3. **Mỗi thao tác phát một sự kiện.** Ghi log theo từ điển sự kiện của Build Brief ngay từ dòng code đầu tiên. Thêm log về sau luôn đắt hơn.
4. **Phiên nào cũng tiếp tục được.** Trạng thái dự án nằm trong repo, không nằm trong trí nhớ của một phiên chat.
5. **Phần cần tư duy giao cho agent, phần lặp lại giao cho automation.** Không dùng AI cho việc một luật if else làm được, và không viết luật cứng cho việc cần đọc hiểu.
6. **Ít thành phần nhất có thể.** Mỗi dịch vụ thêm vào là một thứ phải trông. Chọn stack mặc định, chỉ lệch khi có lý do ghi trong nhật ký quyết định.
7. **Không cài gì chưa kiểm.** Mọi repo, plugin, gói lạ đi qua `kiem-tra-repo` trước.
8. **Đường cập nhật có từ bản đầu tiên.** App nào giao cho người dùng cũng phải tự nhận bản mới: web tự làm mới qua `build.json`, app Android tự tải APK. Thiếu cái này thì mọi bản sửa sau đều kẹt ở máy người dùng.
9. **Lỗi nào cũng ghi lý do.** Mọi nhánh thất bại phát sự kiện kèm `reason`. Khi Sao báo lỗi, đọc log và đo trước, sửa sau. Không báo thành công khi chưa kiểm được kết quả.
10. **Máy thật mới là nghiệm thu.** Trình duyệt máy tính không lộ được lỗi chạm, tốc độ và giới hạn của khung web. Mỗi đợt giao ghi rõ đã thử ở đâu, chưa thử ở đâu.
11. **Mọi lời gọi ra ngoài đều có giới hạn và đường lùi.** Timeout, hạn mức, ngắt mạch, hàng chờ. Nghiệp vụ vẫn chạy khi AI hay API bên ngoài hỏng.
12. **Không có hệ thống mù.** Gói đo dùng chung và nhịp tim gửi về Hub giám sát được cài từ lát cắt đầu tiên, không để tới cuối.

13. **Tìm trước khi viết.** Trước tính năng mới, tìm trong repo, npm, MCP và skill có sẵn, repo mã nguồn mở giải quyết từ 80% trở lên. Khớp đúng và giấy phép MIT hoặc Apache thì dùng luôn; khớp một phần thì bọc mỏng; nhiều thứ khớp yếu thì ghép; không có gì mới tự viết.
14. **Báo xong chỉ sau vòng kiểm sáu pha:** build, kiểm kiểu, lint, test kèm độ phủ, quét bảo mật, đọc lại diff. Báo riêng phần kiểm ở môi trường thật: đã kiểm, chưa kiểm, hay thiếu quyền gì.
15. **Sửa nguyên lý, không sửa ví dụ.** Lỗi do chỉ dẫn hay luồng AI sinh ra thì sửa phần chỉ dẫn gốc rồi chạy lại cả bộ ví dụ chuẩn, không vá riêng một ca.
16. **Xây lại song song.** Dựng lại một phân hệ thì làm trong git worktree, chạy cùng bộ kiểm cho bản cũ và bản mới, bản mới thắng mới gộp. Việc lớn bắt đầu bằng chế độ lên kế hoạch.
17. **Bảo mật từ dòng đầu, không vá cuối.** Lập trình hướng đối tượng, versioning cho API và schema. Secret và ID nhạy cảm không bao giờ xuống frontend; env không đẩy lên hệ thống; mật khẩu hash Argon2id hoặc bcrypt; validate lại ở server; query parameterized. Nạp `bao-mat-stress-test` ngay đầu để chốt 17 lằn ranh và dựng bộ stress test **trước khi code**, rồi chạy lại chính nó sau build.
18. **Luôn lên GitHub và deploy Cloudflare.** Mỗi app đưa code lên GitHub và deploy lên Cloudflare; web qua Cloudflare làm lớp chống DDOS ngoài cùng; bật backup tự động và theo dõi lỗi. Chọn tầng dữ liệu theo độ phức tạp: D1 cho app nhỏ, R2 cho app phức tạp, R2 kết hợp PostgreSQL cho nhiệm vụ quan trọng.

Trước khi bắt đầu dự án mới và trước mỗi lần phát hành, đọc `references/bai-hoc-thuc-chien.md`: các lỗi đã gặp thật, gốc lỗi, và luật để không gặp lại. Bài học gặp ở hai dự án trở lên thì nâng thành luật trong skill và ghi chi tiết vào kho kiến thức.

**Sáu mẫu điều phối agent** dùng khi việc lớn: phân loại rồi giao; chia ra rồi gộp; kiểm chéo đối kháng; sinh nhiều rồi lọc; thi đấu loại; lặp tới khi xong với điều kiện dừng rõ. Chi tiết và ví dụ ở kho, tệp `01-lam-viec-voi-claude-code.md`.

**Luật cố định của mỗi repo app nằm trong `CLAUDE.md` ở gốc:** kiến trúc, ranh giới bảo mật, bất biến nghiệp vụ, cách chứng minh một thứ đúng. Thư mục con có quy ước riêng thì có `CLAUDE.md` riêng.

## Stack mặc định

| Lớp | Lựa chọn mặc định | Đổi khi |
|---|---|---|
| Giao diện | React, TypeScript, Vite, Tailwind v4, shadcn/ui, dạng PWA | Trang tĩnh đơn giản thì HTML thuần |
| Biểu đồ | Thư viện chart Mebius qua shadcn CLI, phần thiếu thì dựng thêm cùng phong cách | Xem `references/dashboard-charts.md` |
| Logic và API | Cloudflare Workers | Cần Postgres hoặc tác vụ nặng thì theo `kien-truc-he-thong-van-hanh` |
| Dữ liệu | D1 cho vận hành, R2 cho tệp và log thô | Doanh nghiệp sống trên Lark thì Lark Base |
| Automation | n8n cho nối ngoài và chạy ngầm, automation của Lark cho việc nằm trọn trong Lark | |
| Phần cần tư duy | Agent trên Claude cho việc khó; model miễn phí cho phân loại, tách thông tin, chép lời, tóm tắt | Xem `references/he-agent.md` và mục Dựng AI Gateway |
| Cổng AI | Worker AI Gateway riêng, phía sau là Cloudflare AI Gateway | Không bao giờ gọi thẳng nhà cung cấp từ n8n, Lark hay frontend |
| Giám sát | Hub giám sát riêng trên Workers, Analytics Engine, D1, bot Telegram | Mọi dự án nối vào từ lát cắt đầu, xem mục Chống quá tải và giám sát |
| Đo hành vi | SDK `ops-track`, Worker `collect` của Hub, R2 tầng thô, Analytics Engine, bảng chỉ số D1 | Mọi app có người dùng gắn từ lát cắt đầu, theo skill `do-luong-hanh-vi` |
| Gói Cloudflare | Workers Paid cho mọi app chạy thật | Gói free chỉ 10 ms CPU và 50 subrequest mỗi request, chỉ để trình diễn |
| Kiểm tải | k6 với bốn bài: tải đều, đỉnh, ngâm, tìm trần | Chạy trên môi trường thử có D1 riêng, xem kết quả trên Hub |
| Kênh với người dùng | Zalo Bot, Zalo OA, Lark bot, PWA | Chuyên đề CRM Zalo thì nạp `crm-zalo` |

Trước khi dùng một thư viện hay dịch vụ trong stack, tra phiên bản và cách dùng hiện hành. Kiến thức về thư viện frontend và dịch vụ cloud cũ rất nhanh.

## Quy trình build

Chi tiết từng bước ở `references/quy-trinh-build.md`. Tóm tắt:

1. **Nhận Build Brief và chất vấn.** Đọc hết, liệt kê điểm mơ hồ, hỏi Sao một lượt. Dùng cách chất vấn của bộ skill Matt Pocock khi có.
2. **Dựng repo và môi trường.** Cấu trúc thư mục, tệp trạng thái, CLAUDE.md, môi trường thử và thật. Xem `references/claude-code-setup.md`.
3. **Chia việc thành lát cắt.** Mỗi lát là một luồng người dùng thấy được, có tiêu chí nghiệm thu lấy từ Build Brief.
4. **Build từng lát.** Mô hình dữ liệu và test luật, API, giao diện, log sự kiện, kiểm tra, ghi thay đổi.
5. **Giao diện và dashboard.** Theo `references/giao-dien.md` và `references/dashboard-charts.md`.
6. **Nối automation và agent.** Theo `references/he-agent.md`, và file n8n, Lark của skill kiến trúc.
7. **Nghiệm thu theo kịch bản.** Chạy từng kịch bản trong Build Brief, gồm ngoại lệ và đi lùi. Kiểm UX và UI theo `references/kiem-thu-ux-ui.md`, bảo mật và chịu tải theo skill `bao-mat-stress-test`.
8. **Qua cổng phát hành.** Xem mục Cổng phát hành bên dưới.
9. **Triển khai và bàn giao.** Chạy song song, tài liệu vận hành một trang, giám sát.

Sau mỗi phiên làm việc: cập nhật tệp bàn giao, nhật ký thay đổi, số phiên bản.

## Khi nào đọc file nào

| Việc | File |
|---|---|
| Bắt đầu hoặc tiếp tục một dự án, chia việc, test, triển khai | `references/quy-trinh-build.md` |
| Thiết kế giao diện, làm cho app có cá tính | `references/giao-dien.md`, rồi nạp skill `he-thiet-ke-giao-dien` cho token, trạng thái, tiếng Việt và danh sách kiểm |
| Dựng dashboard, chọn và cài chart | `references/dashboard-charts.md` |
| Thiết kế hệ có agent, chia việc giữa agent và automation | `references/he-agent.md` |
| Cấu hình Claude Code, CLAUDE.md, skill Matt Pocock, plugin | `references/claude-code-setup.md` |
| Tư duy làm việc với AI để viết app: spec, ngữ cảnh, vòng phản hồi, bản thử và bản thật | `references/coding-thoi-dai-moi.md` |
| Viết Build Brief và nghiệm thu theo chuẩn nền của app hàng đầu, mổ xẻ app tham chiếu | `references/chuan-app-dinh.md` |
| App cần nghe hoặc nói: đọc chính tả, đọc thành tiếng, lệnh giọng nói, hội thoại thời gian thực | `references/voice.md` |
| Dựng một năng lực AI chưa từng làm, học từ kho dự án mẫu, lộ trình kỹ sư AI | `references/hoc-tu-du-an-mau.md` |
| Cần một năng lực repo ngoài đã làm sẵn, chọn plugin cho dự án, xem repo nào đã kiểm | `references/kho-repo.md` |
| Bắt đầu dự án mới, trước mỗi lần phát hành, khi gặp lỗi lạ trên điện thoại, app Android bọc web, cập nhật app, iPhone | `references/bai-hoc-thuc-chien.md` |
| Lập và chạy kế hoạch kiểm thử UX, UI, ma trận thiết bị, biên bản kiểm trên máy thật | `references/kiem-thu-ux-ui.md` |
| Stress test, kiểm bảo mật, cổng bảo mật trước khi mở cho người ngoài | nạp skill `bao-mat-stress-test`, đọc `bao-mat-stress-test/references/stress-test-bao-mat.md` |

## Dựng AI Gateway

Khi app hoặc automation cần AI, dựng một Worker riêng làm cổng. Mọi nơi gọi chỉ biết tên task, không biết tên model. Cách chọn làn và lý do nằm ở skill `kien-truc-he-thong-van-hanh`, mục Tầng AI. Trước khi viết code, tra lại hạn mức và tên model hiện hành của từng làn.

**Endpoint**

- `POST /v1/task/<tên-task>` nhận `{ input, context }`, trả `{ ok, data, confidence, needs_human, provider, model, prompt_version, trace_id }`.
- `POST /v1/chat/completions` dạng OpenAI cho node AI của n8n; vẫn bắt buộc header `x-task` để áp đúng hợp đồng task.
- Xác thực bằng service token riêng cho từng nơi gọi. App cùng tài khoản Cloudflare gọi qua Service Binding.

**Hợp đồng task** nằm trong `gateway/tasks.ts`, có phiên bản trong repo:

```ts
'lead-intake': {
  dataClass: 'personal',                 // public | internal | personal
  lanes: ['wai:@cf/qwen/qwen3-30b-a3b-fp8', 'wai:@cf/openai/gpt-oss-20b', 'paid:claude-haiku'],
  prompt: 'lead-intake@3', schema: LeadIntake, maxOutTokens: 300,
  timeoutMs: 8000, urgent: true, cache: false, dailyCostCapUsd: 1,
},
```

Đổi model là sửa dòng `lanes` rồi chạy lại bộ ví dụ kiểm. Không sửa workflow.

**Năm bước mỗi lần gọi**

1. Xác thực, tra hợp đồng task, kiểm công tắc tắt khẩn trong KV.
2. Che dữ liệu cá nhân: số điện thoại Việt Nam, email, số CCCD 12 chữ số, và tên khách đã biết từ CRM thay bằng mã `[SDT_1]`, `[TEN_1]`. Bảng đối chiếu chỉ nằm trong bộ nhớ của lần gọi, trả lại giá trị thật sau khi có kết quả.
3. Chọn làn: bỏ qua làn có quyền train khi `dataClass` là `personal`; bỏ qua làn đang ngắt mạch hoặc đã chạm 80% hạn mức. Sổ hạn mức đặt trong Durable Object để đếm đúng khi nhiều request chạy song song.
4. Gọi qua Cloudflare AI Gateway với timeout. Gặp 429 thì đọc `Retry-After` và ngắt mạch làn đó tới lúc ấy; gặp 5xx hoặc quá giờ thì sang làn kế.
5. Kiểm JSON theo schema. Sai thì thử lại một lần với lời nhắc sửa định dạng, rồi sang làn kế. Hết làn: việc gấp trả `needs_human: true`, việc không gấp đẩy vào Cloudflare Queues chờ reset.

**Bảng `ai_calls` trên D1:** `trace_id, task, prompt_version, provider, model, lane_index, data_class, input_tokens, output_tokens, latency_ms, cost_usd, status, reason, human_edited, created_at`. `status` là `ok`, `fallback`, `invalid`, `human` hoặc `queued`. Không lưu nguyên văn đầu vào có dữ liệu cá nhân; lưu bản đã che hoặc chỉ lưu hash. `human_edited` được cập nhật khi người sửa kết quả ở thẻ duyệt, và là chỉ số để nâng hoặc hạ bậc automation.

**Prompt an toàn:** chỉ dẫn nằm trong system, nội dung khách nằm trong một khối dữ liệu có rào rõ. Model chỉ được trả JSON theo schema, không có công cụ, không tự gửi tin. Schema luôn có trường `needs_human` và `reason` để model báo khi không chắc.

**Bí mật:** key nhà cung cấp chỉ nằm trong Worker secret hoặc kho key của Cloudflare AI Gateway, do Sao tự nhập. Không đặt key trong n8n, Lark, frontend hay repo.

**Thi đấu model** bằng `scripts/eval.ts`: chạy bộ 30 tới 50 ca thật đã che qua mọi làn ứng viên, lấy Claude Haiku làm mốc so. Xuất độ đúng, tỷ lệ JSON hợp lệ, thời gian p50 và p95, chi phí. Một model vào làn chính khi đúng từ 90%, JSON hợp lệ từ 98%, không làm theo lệnh nằm trong tin khách, và biết trả `needs_human` khi không chắc. Chạy lại mỗi tháng và mỗi khi nhà cung cấp đổi model.

**Thứ tự build:** lát cắt đầu gồm một task, một làn Workers AI, che dữ liệu, schema, log. Fallback, sổ hạn mức, hàng chờ và cache làm ở lát cắt sau, khi đã có số đo.

## Mẫu code để scale

Lý do và cách chọn nằm ở `kien-truc-he-thong-van-hanh`, mục Thuật toán và kiến trúc để scale. Mục này là cách viết. Các mẫu dùng chung đặt trong `packages/scale-kit` cạnh `packages/ops-telemetry`.

**Truy vấn D1**

- Index cho cột trong `WHERE`, `ORDER BY`, `JOIN`; index ghép theo thứ tự lọc, ví dụ `(tenant_id, status, updated_at)`. Chạy `EXPLAIN QUERY PLAN` cho truy vấn quan trọng; `SCAN` trên bảng lớn là lỗi.
- Phân trang bằng con trỏ: `WHERE (updated_at, id) < (?, ?) ORDER BY updated_at DESC, id DESC LIMIT 50`. Không dùng `OFFSET`.
- Không truy vấn trong vòng lặp; gộp bằng `IN (...)` hoặc `db.batch()`. Một `batch` tính là một truy vấn và chạy trong một giao dịch. Tối đa 100 tham số mỗi truy vấn; ghi hoặc xóa lớn chia đợt khoảng 1.000 dòng.
- Tiền là số nguyên VNĐ; thời gian là số nguyên mili giây UTC; khóa chính ULID hoặc UUIDv7 sinh ở app; xóa mềm bằng `deleted_at`; mỗi đổi schema là một file migration có số thứ tự.
- Người dùng ở nhiều nơi thì bật read replication và dùng `withSession()`; trả bookmark cho client qua header để người vừa ghi luôn đọc thấy dữ liệu của mình.
- App nhiều khách dữ liệu lớn: một D1 cho mỗi khách, Hub giữ bảng `tenant_id` sang database, Worker chọn binding theo bảng đó.

**Khóa lạc quan** cho mọi bản ghi nhiều người sửa:

```sql
UPDATE deals SET stage = ?, version = version + 1, updated_at = ?
WHERE id = ? AND version = ?;   -- 0 dòng đổi: người khác vừa sửa, báo và tải lại
```

**Outbox**, ghi nghiệp vụ và việc cần gửi trong cùng một giao dịch:

```ts
await env.DB.batch([
  env.DB.prepare('INSERT INTO orders (id, tenant_id, total_vnd, created_at) VALUES (?, ?, ?, ?)').bind(id, t, total, now),
  env.DB.prepare('INSERT INTO outbox (id, topic, payload, created_at) VALUES (?, ?, ?, ?)').bind(ulid(), 'order.created', JSON.stringify({ id }), now),
]);
// cron hoặc consumer đọc outbox chưa gửi, gửi Zalo, Lark, Hub với khóa idempotency = outbox.id, rồi đánh dấu sent_at
```

**Consumer của Queues chịu được trùng:** mỗi message mang mã riêng; ghi bằng `INSERT ... ON CONFLICT(id) DO NOTHING` hoặc truyền mã làm khóa idempotency cho API ngoài. `ack` từng message sau khi xong, `retry` kèm delay khi lỗi tạm, quá số lần thì vào hàng đợi lỗi. Hàng đợi đầy quá ngưỡng thì API nhận việc trả 503 kèm `Retry-After`.

**Giới hạn tốc độ sliding window counter** trong Durable Object, mỗi khóa chỉ lưu 2 số:

```ts
// rate = prev * (1 - elapsed / window) + curr; cho qua nếu rate < limit
const w = 60_000, now = Date.now(), start = now - (now % w);
if (state.start !== start) { state.prev = state.start === start - w ? state.curr : 0; state.curr = 0; state.start = start; }
const rate = state.prev * (1 - (now - start) / w) + state.curr;
if (rate >= limit) return { ok: false, retryAfterMs: w - (now - start) };
state.curr++; return { ok: true };
```

Gọi API ngoài có burst như Zalo, Haravan, Lark dùng token bucket trong Durable Object của từng API; gửi Telegram, email hàng loạt đẩy ra đều như leaky bucket.

**Cache**: khóa có phiên bản như `product:88:v14` thay vì xóa cache; trả bản cũ ngay và làm mới ở nền bằng `ctx.waitUntil`; cộng vài giây ngẫu nhiên vào TTL; khóa phổ biến thì gộp các request đang chờ vào một lần tải trong Durable Object. Không cache kết quả kiểm quyền, số dư, công nợ, tồn kho đang bán nhanh.

**Đỉnh tải ghi**: app sự kiện, minigame dùng mẫu write-behind. Durable Object nhận lượt ghi, giữ trong SQLite của nó, alarm mỗi 2 tới 5 giây ghi D1 theo lô bằng `db.batch()`. Bộ đếm toàn cục vượt 1.000 lượt ghi mỗi giây thì chia N object theo `hash(user) % N`, đọc thì cộng.

**Chọn làn và chia việc bằng hai lựa chọn ngẫu nhiên:** lấy ngẫu nhiên 2 ứng viên cùng mức ưu tiên, chọn ứng viên có tải hiện tại chia công suất thấp hơn. Dùng cho làn AI cùng hạng và cho chia lead; chạy trong một Durable Object để hai yêu cầu cùng lúc không chọn trùng.

**PWA offline**: thao tác vào hàng đợi IndexedDB kèm khóa idempotency; gửi theo thứ tự khi có mạng; số lượng gửi phần tăng giảm chứ không gửi số cuối; trạng thái nghiệp vụ kiểm bằng khóa lạc quan.

**Kiểm tải bằng k6 trước khi mở cho nhiều người:** tải đều gấp 2 giờ cao điểm trong 15 phút, p95 dưới mục tiêu và lỗi dưới 0,1%; đỉnh từ 0 lên gấp 5 trong 30 giây, không có lỗi overloaded; ngâm 4 giờ, không chạm hạn mức ngày và không chậm dần; tìm trần, ghi con số trần và điểm nghẽn vào Blueprint.

## Chống quá tải và giám sát

Thiết kế và lý do nằm ở `kien-truc-he-thong-van-hanh`, mục Quản trị rủi ro và giám sát. Mục này là cách dựng.

**Gói đo dùng chung** cho mọi dự án trên Workers, đặt trong `packages/ops-telemetry`: `guardAiTrigger`, `recordAiCall`, `recordApiCall`, `recordJob`, `heartbeat`, `killSwitch`. Dự án mới chỉ cài gói, đặt `SYSTEM_ID`, `TENANT_ID`, `HUB_URL` và secret `HUB_TOKEN`. Gửi về Hub theo lô tối đa 100 sự kiện bằng `ctx.waitUntil`; Hub lỗi thì giữ tạm trong D1 của app và gửi bù. Không gửi nguyên văn dữ liệu cá nhân.

**`guardAiTrigger(entity, fields, actor)`**, gọi sau mỗi lần lưu, trước khi tạo job AI:

1. `actor_type` là `system` thì dừng, ghi `deduped` với lý do `system_write`.
2. Tính hash các trường AI thật sự đọc, theo danh sách khai báo trong hợp đồng task. Trùng hash của lần AI trước thì dừng.
3. Gửi vào Durable Object của bản ghi đó: đặt alarm 60 giây, lần lưu mới đặt lại alarm. Bản ghi đang trong giờ nghỉ 10 phút sau lượt trước thì dời alarm tới hết giờ nghỉ.
4. Khi alarm chạy: kiểm hạn mức người dùng, task, hệ thống trong Durable Object đếm. Đạt thì đẩy đúng một job vào Cloudflare Queues với khóa idempotency `entity_id + hash`. Không đạt thì để chờ và báo cho giao diện.

Rate Limiting binding của Cloudflare chỉ đếm gần đúng, đếm riêng từng vùng và chỉ có chu kỳ 10 hoặc 60 giây. Chỉ dùng nó để chặn thô ở cửa API, không dùng để đếm hạn mức AI.

**Ngắt mạch trong AI Gateway:** một Durable Object cho mỗi làn và mỗi API ngoài, giữ trạng thái đóng, mở, nửa mở. Mở khi lỗi trên 20% trong 5 phút, gặp 429, hoặc hạn mức chạm 95%. Giờ chờ theo `Retry-After`; không có thì 60 giây, gấp đôi mỗi lần thử lỗi, tối đa 30 phút, cộng jitter. Nửa mở cho đúng một request thật đi qua. Chuyển làn sớm khi dự báo, bằng số đã dùng cộng tốc độ 15 phút nhân thời gian tới reset, vượt 95% hạn mức.

**Hàng chờ và chống đứng:** mọi việc AI không gấp chạy qua Queues có hàng chờ lỗi; consumer có timeout; chỉ Gateway được thử lại, n8n và app tắt retry khi gọi Gateway; cron mỗi 5 phút quét job `running` quá 15 phút, chuyển `failed` và báo Hub; mọi việc có đường lùi về người làm.

**Công tắc tắt khẩn:** cờ `kill:<task>` trong KV, Gateway và `guardAiTrigger` đọc trước mỗi lần chạy. Hub bật được cờ qua API quản trị có token riêng.

**Hub giám sát** là một repo riêng: Worker `ingest`; Workers Analytics Engine cho điểm thô, giữ 3 tháng, tối đa 250 điểm mỗi lần chạy Worker; D1 cho danh mục hệ thống, số gộp theo giờ, sự cố, hậu kiểm; cron mỗi phút chạy bộ luật; hàng chờ gửi Telegram dưới 15 tin mỗi phút mỗi nhóm; webhook bot kiểm header `secret_token`; nút trên tin chỉ nhận từ user ID được phép. Với n8n: mỗi workflow quan trọng có Error Workflow gửi về `/ingest`, workflow theo lịch gửi nhịp tim.

**Test bắt buộc trước khi phát hành phần có AI hoặc API tính lượt:**

- 50 lần lưu cùng bản ghi trong 1 phút sinh tối đa 1 lượt AI; sửa giá hay tồn kho sinh 0 lượt.
- Kết quả AI ghi ngược vào bản ghi không sinh lượt AI mới.
- Key sai ở làn chính: ngắt mạch mở, task chạy tiếp trên làn khác, Hub nhận P2.
- Hạn mức giả về 0 ở mọi làn: việc vào hàng chờ, Hub nhận P1, nghiệp vụ không đứng.
- Tắt nhịp tim: Hub báo P1 sau 15 phút.

## Trang hướng dẫn sử dụng trong app

App nào giao cho người dùng cũng có trang `/huong-dan`, viết theo quy trình, không theo màn hình.

- **Cấu trúc:** bắt đầu nhanh ba bước; theo vai trò, lọc theo quyền tài khoản; theo quy trình; trạng thái và ý nghĩa; câu hỏi hay gặp; có gì mới.
- **Mỗi quy trình:** kết luận trước; tối đa 7 bước; mỗi bước ghi ai làm, bấm vào đâu, thấy gì; tên nút in đậm đúng như giao diện; ảnh chụp đánh số, che dữ liệu khách; cuối trang là lỗi hay gặp.
- **Sơ đồ đúng loại:** quy trình duyệt dùng workflow; nhiều vai qua lại dùng sequence; trạng thái lead, deal, đơn dùng lifecycle; tiền và chứng từ đi đâu dùng dataflow; hệ thống gồm gì dùng architecture. Dựng bằng skill `archify` nếu đã cài, xuất SVG đặt cạnh tệp hướng dẫn.
- **Nơi lưu:** markdown trong `docs/huong-dan/` của repo app, mỗi quy trình một tệp. Mỗi màn hình có nút `?` mở đúng bước liên quan.
- **Đo:** phát sự kiện `guide_viewed` kèm quy trình và bước theo chuẩn của `do-luong-hanh-vi`. Bước hay được mở ngay sau một lỗi là chỗ giao diện cần sửa.

Chi tiết ở kho, tệp `03-trang-huong-dan-va-so-do-quy-trinh.md`.

## Cổng phát hành

Không giao bản nào cho người dùng thật khi còn một dòng chưa qua:

| Cổng | Kiểm |
|---|---|
| Luật | Test luật xanh, typecheck sạch |
| Luồng | Kịch bản nghiệm thu chạy hết trên local |
| Cập nhật | Bản mới tới được máy đang chạy **bản cũ nhất**: web tự làm mới, APK cài đè được |
| Máy thật | Biên bản kiểm trên ít nhất một Android và một iPhone (`kiem-thu-ux-ui.md` mục 11) |
| Bảo mật | Nạp skill `bao-mat-stress-test`; qua 17 lằn ranh và cổng bảo mật (`bao-mat-stress-test/references/stress-test-bao-mat.md` mục 12). Bộ test đã viết từ pha kiến trúc, nay chạy lại chính nó — không viết test mới theo cách đã code. Không secret/ID trên frontend; env không lên hệ thống; mật khẩu hash Argon2id/bcrypt; rate limit login; session hết hạn; xóa debug log; không show stack; validate ở server; query parameterized; IDOR và leo quyền đã thử; HTTPS redirect, security header, cookie HttpOnly+Secure+SameSite, CORS không `*`; upload giới hạn loại, ảnh/video nén webp, video ≤20MB hoặc link FB/YT/TikTok |
| Hạ tầng | DB không public, DB user quyền tối thiểu; web qua Cloudflare chống DDOS; backup tự động và theo dõi lỗi đã bật; code đã lên GitHub và deploy lên Cloudflare; tầng dữ liệu đúng loại app (D1 nhỏ / R2 phức tạp / R2+PostgreSQL quan trọng) |
| Lỗi có lý do | Mọi nhánh thất bại mới ghi sự kiện kèm lý do |
| AI | Mỗi task AI đạt tiêu chí trên bộ ví dụ kiểm, có công tắc tắt khẩn, có trần chi phí ngày, dữ liệu cá nhân không ra làn có quyền train |
| Chống quá tải | Các test bắt buộc ở mục Chống quá tải và giám sát đều xanh |
| Giám sát | `system_id` đã có trong danh mục Hub; nhịp tim và các bảng đo đã về Hub; một cảnh báo thử P1 đã tới Telegram; mỗi loại P1 có runbook |
| Đo hành vi | `tracking-plan.json` hợp lệ; test sự kiện luồng chính xanh; sự kiện đã về Hub và hiện trên dashboard hành vi; khối sức khỏe dữ liệu xanh; banner đồng ý chạy nếu là app cho khách cuối |
| Scale | Blueprint có ước lượng tải; bốn bài k6 đạt; không truy vấn nào `SCAN` bảng lớn; không có Durable Object toàn cục trên đường nóng; chạy trên Workers Paid |
| Hướng dẫn | Mỗi quy trình mới hoặc đổi đều có trang hướng dẫn và sơ đồ cập nhật; mục "Có gì mới" đã ghi |
| Kết nối | Nếu app có API, MCP, CLI hay MCP client: qua cổng phát hành của `ket-noi-mcp-cli-api` |
| Ghi chép | CHANGELOG có mục "đã thử ở đâu, chưa thử ở đâu", HANDOFF cập nhật, có cách quay lại |

Bản sửa gấp vẫn qua cổng Luật, Luồng, Cập nhật. Các cổng còn lại ghi rõ là chưa qua trong CHANGELOG.

## Ranh giới quyết định

Skill này tự quyết: cấu trúc code, thư viện trong stack, chi tiết giao diện, cách tối ưu.

Phải quay lại `kien-truc-he-thong-van-hanh` rồi mới làm tiếp: thêm hoặc đổi thực thể, đổi định nghĩa chỉ số, đổi luật chuyển trạng thái, đổi bậc automation, thêm đầu nối, đổi nơi lưu dữ liệu.

Phải hỏi Sao trước: mọi thứ tốn tiền định kỳ, mọi thay đổi trên hệ thống đang chạy thật, gửi tin ra ngoài cho người thật, xóa dữ liệu, cấp quyền, thêm tên miền hoặc bản ghi DNS mới.

## Kho kiến thức

Skill này giữ cách build, mẫu code và cổng phát hành. Giải thích, số liệu chi tiết và nguồn nằm ở kho kiến thức, có hai bản giống nhau, đọc theo thứ tự:

1. **GitHub, ưu tiên.** File kiến thức nằm trong thư mục `kien-thuc/` của các repo công cụ (không còn thư mục con, tên file giữ nguyên). Tra bảng "Vị trí file kiến thức" trong `docs/nang-luc-skill.md` của repo `nguyensaovecom/sao-home` để biết file ở repo nào. Trong Claude Code thì `git pull` bản clone ở `D:\Hộp đồ nghề Claude\<repo>` rồi đọc file.
2. **Google Drive, dự phòng.** Thư mục "Kho kiến thức hệ thống", mã `1Q-OWl6FXosGMHnWhEWYxnbOKfMF9TW3O`. Tìm Google Doc theo tên rồi đọc.
3. Không đọc được cả hai thì build theo skill và nói rõ với Sao là chưa đọc được kho.

Chỉ mở file đúng việc:

| Khi làm việc này | Mở file |
| --- | --- |
| Dựng AI Gateway, viết hợp đồng gọi task, nối n8n hoặc Lark, chạy thi đấu model | `01-ai-mien-phi-va-ai-gateway.md` |
| Dựng bảng đo, ngắt mạch, chặn lưu lắt nhắt, hàng đợi, cảnh báo Telegram, runbook | `02-quan-tri-rui-ro-va-hub-giam-sat.md` |
| Gắn SDK ops-track, viết tracking plan, dựng dashboard hành vi | `03-do-luong-hanh-vi-va-du-lieu-ve-hub.md` |
| Viết truy vấn D1, chọn nơi lưu, write-behind, rate limit, cache, kiểm tải k6 | `04-thuat-toan-va-kien-truc-scale.md` |
| Bắt đầu dự án, chia việc cho agent, dựng vòng kiểm, ghi bài học, xây lại phân hệ | `01-lam-viec-voi-claude-code.md` |
| Dựng API, MCP server, CLI, MCP client, bọc phần mềm chưa có API | `02-ket-noi-mcp-cli-api.md` |
| Viết trang hướng dẫn trong app, vẽ sơ đồ quy trình | `03-trang-huong-dan-va-so-do-quy-trinh.md` |
| Nạp repo mới vào hệ chuyên môn, tra repo đã kiểm | `00-quy-trinh-nap-repo-va-so-repo.md` |
| Phân hệ quản lý dự án, Rust hóa, gia sư, tài chính, chưng cất năng lực, game, studio video, tự host | `kien-thuc/04-…` tới `kien-thuc/11-…` trong repo `skill-phan-he`; vị trí từng file xem bảng "Vị trí file kiến thức" trong `sao-home/docs/nang-luc-skill.md` |

**Luật cập nhật, mặc định cho mọi lần.** Khi Sao giao nhiệm vụ hay kiến thức mới cần đưa vào skill hoặc tài liệu, làm theo `sao-home/docs/cap-nhat-skill.md`: sửa đúng skill và đúng file `kien-thuc/` trong repo GitHub của bộ đồ nghề, cập nhật sổ năng lực, commit, Sao quyết push. Không cập nhật thẻ skill trên claude.ai hay Google Doc trên Drive nữa; bản Drive chỉ còn là bản dự phòng để đọc. Kho không bao giờ chứa key, mật khẩu, token hay dữ liệu cá nhân của khách.

## Bộ skill liên kết

**Luật bắt buộc: 5 skill lõi `kien-truc-he-thong-van-hanh`, `build-app-van-hanh`, `he-thiet-ke-giao-dien`, `do-luong-hanh-vi` (Hubdata), `bao-mat-stress-test` luôn được nạp cùng nhau** cho mọi task thiết kế, xây, sửa, nâng cấp hay audit một app hoặc hệ thống, dù Sao chỉ nhắc tới một skill. Nạp bằng công cụ Skill ngay đầu task, không cần Sao nhắc. Các skill còn lại nạp khi việc chạm tới chúng.

| Skill | Nạp khi |
|---|---|
| `kien-truc-he-thong-van-hanh` | Lõi. Chứa Build Brief, hub dữ liệu, chỉ số, n8n, Lark, PWA |
| `he-thiet-ke-giao-dien` | Lõi. Token, trạng thái, tiếng Việt, danh sách kiểm giao diện |
| `do-luong-hanh-vi` | Lõi (Hubdata). Tracking, SDK ops-track, dashboard hành vi, đưa data về Hub |
| `bao-mat-stress-test` | Lõi. Cố vấn bảo mật ở đầu, đao phủ kiểm lại ở cuối, stress test |
| `crm-zalo` | Dự án là CRM hoặc có kênh Zalo với khách hàng |
| `kiem-tra-repo` | Trước mỗi lần clone, cài, chạy mã bên ngoài |
| `brief-app` | Sao bắt đầu một dự án mới hoặc đưa ý tưởng còn thô: thu brief qua bảng chọn và trang Phiếu Brief App trước khi làm |
| `do-luong-hanh-vi` | App có người dùng: gắn SDK `ops-track`, tracking plan, dựng đường dữ liệu về Hub và dashboard hành vi |
| `ket-noi-mcp-cli-api` | App cần API, MCP server, CLI, MCP client, hoặc cần điều khiển phần mềm chưa có API |
| `archify` | Vẽ sơ đồ quy trình, sơ đồ hệ thống cho trang hướng dẫn hay tài liệu bàn giao. Là skill bên ngoài, Sao cài riêng |
| `he-ads` | App hay web có chạy quảng cáo: tracking chuyển đổi, Conversion API, phân hệ quản lý quảng cáo, báo cáo CPA và ROAS thật từ CRM |
| `he-thiet-ke-giao-dien` | Mọi màn hình, landing page, mockup: token chữ, khoảng cách, màu hai lớp, trạng thái, Astryx cho app React, ThreeUI cho hero, kiểm tiếng Việt |
| `he-nghien-cuu` | Cần nghiên cứu thị trường, đối thủ, tín hiệu người dùng trước khi chốt tính năng |

**Các skill phân hệ của hệ chuyên môn Build app.** Nạp thêm đúng phân hệ khi app có phần đó, cùng bộ 5 skill lõi:

| Skill | Nạp khi app có |
|---|---|
| `phan-he-quan-ly-du-an` | Quản lý việc, dự án, ticket, agent được giao việc |
| `phan-he-tai-chinh` | Thu chi, dòng tiền, ngân sách, đối soát, đầu tư, trading |
| `phan-he-gia-su` | Đào tạo, khóa học, luyện kỹ năng |
| `chung-cat-nang-luc` | Lưu cách làm việc của người giỏi thành skill |
| `phan-he-lam-game` | Game, minigame chiến dịch |
| `phan-he-studio-video` | Tạo video AI trong app |
| `tu-host-phan-he` | Công cụ mã nguồn mở tự host thay dịch vụ trả phí |
| `rust-hoa-phan-nang` | Hệ thống nặng: Claude đo và khuyên, chỉ chạy khi Sao đồng ý, chỉ cho đúng app đó |

Skill có sẵn nên dùng kèm: `modern-web-guidance` trước khi viết HTML, CSS, JavaScript phía trình duyệt, `frontend-design` và `artifact-design` cho giao diện, `dataviz` cho biểu đồ, `web-artifacts-builder` cho bản mẫu trong chat, `zalo-zbs-template` cho mẫu tin Zalo.

Nếu một skill trong bộ không có trong danh sách skill của phiên, nói với Sao là skill đó chưa được cài và làm phần còn lại.