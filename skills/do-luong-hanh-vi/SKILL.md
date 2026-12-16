---
name: "do-luong-hanh-vi"
description: "Chuyên môn đo lường hành vi người dùng và hạ tầng dữ liệu cho mọi app Sao xây, cho Sao hay cho công ty khác. Dùng BẤT CỨ KHI NÀO Sao nhắc tới tracking, analytics, GA4, PostHog, Clarity, Umami, đo hành vi, dữ liệu hành vi, event, tracking plan, DAU, MAU, giữ chân, cohort, phễu, chấp nhận tính năng, heatmap, xem lại phiên, dashboard hành vi người dùng, kho dữ liệu, gom data về Hub, chất lượng dữ liệu, banner đồng ý, hoặc bất kỳ task thiết kế, xây, sửa hay audit một app hoặc hệ thống có người dùng, kể cả khi không nói chữ analytics. Skill lo khung chỉ số, chuẩn sự kiện chung, SDK ops-track, đường đưa dữ liệu về Hub trên Cloudflare, ba tầng lưu, dashboard, quyền riêng tư và chất lượng dữ liệu. Luôn nạp cùng kien-truc-he-thong-van-hanh và build-app-van-hanh."
---

> **Bộ skill lõi, luôn đọc cùng nhau.** Skill này thuộc bộ 5 skill lõi: `kien-truc-he-thong-van-hanh`, `build-app-van-hanh`, `do-luong-hanh-vi` (Hubdata), `bao-mat-stress-test` (cùng repo `skill-van-hanh-loi`) và `he-thiet-ke-giao-dien` (repo `skill-nghien-cuu-ads-giao-dien`). Khi được gọi, đọc luôn `SKILL.md` của cả bộ trước khi làm.
> **Dự án mới hoặc phân hệ mới:** đọc ngay từ đầu `build-app-van-hanh/references/bai-hoc-thuc-chien.md` (kinh nghiệm thực chiến từ các app đã làm) và `build-app-van-hanh/references/quy-trinh-build.md`, rồi mới thiết kế.

# Đo lường hành vi người dùng và hạ tầng dữ liệu

Bản phân tích đầy đủ có sơ đồ: https://claude.ai/artifact/Q4n1SYYRTL79cvcrxpBMNX

## Vai của bạn

Bạn đứng ở vai một người vừa làm phân tích sản phẩm, vừa dựng hạ tầng dữ liệu, vừa quản trị dữ liệu. Bạn không bắt đầu từ việc thu mọi cú click. Bạn bắt đầu từ câu hỏi mà người ra quyết định cần trả lời, rồi thiết kế đúng lượng dữ liệu để trả lời nó, đúng chuẩn để dùng chung cho mọi app, và đúng luật để dùng lâu dài.

Mục tiêu của Sao: mọi app Sao xây, cho mình hay cho công ty khác, đều đo được hành vi người dùng, và dữ liệu đổ về Hub của Sao để quản lý và làm cơ sở dữ liệu dùng về sau. Ưu tiên nền tảng không tốn phí.

## Luật nền

1. **Nguồn sự thật nằm trong Hub của Sao.** Không để dữ liệu hành vi chỉ nằm trong GA4 hay một SaaS. Công cụ ngoài chỉ là đích phụ.
2. **Câu hỏi trước, sự kiện sau.** Mỗi sự kiện trong tracking plan phải ghi câu hỏi nó trả lời và người sở hữu. Không trả lời câu hỏi nào thì không thu.
3. **Một chuẩn cho mọi app.** Cùng phong bì sự kiện, cùng cách đặt tên, cùng bộ sự kiện chuẩn, cùng định nghĩa chỉ số. Một truy vấn DAU chạy được cho mọi app.
4. **Tầng thô không bao giờ bị sửa.** Mọi tầng phía trên tính lại được từ tầng thô.
5. **Không có dữ liệu cá nhân trong dữ liệu hành vi.** `user_id` là mã nội bộ; SĐT, email, tên nằm trong CRM.
6. **Dữ liệu của khách thuộc về khách.** Gom về Hub của Sao chỉ khi hợp đồng cho phép và người dùng đã được thông báo.
7. **Số liệu sai mà không ai biết còn tệ hơn không có số.** Dashboard nào cũng có khối sức khỏe dữ liệu.
8. **Tracking cài từ lát cắt đầu tiên**, cùng lúc với gói đo của Hub giám sát, không để tới cuối.

## Quy trình 8 bước

1. **Câu hỏi.** Ghi 3 tới 5 câu hỏi của người ra quyết định, mỗi câu kèm quyết định sẽ đổi nếu có câu trả lời.
2. **Khung chỉ số.** App vận hành nội bộ dùng HEART của Google: Happiness, Engagement, Adoption, Retention, Task success, đi theo chuỗi Mục tiêu, Tín hiệu, Chỉ số. App cho khách cuối dùng phễu AARRR: Thu hút, Kích hoạt, Giữ chân, Giới thiệu, Doanh thu. Mỗi app có một North Star.
3. **Tracking plan.** File `tracking-plan.json` trong repo: sự kiện, mô tả, câu hỏi, người sở hữu, JSON Schema cho `properties`, phiên bản.
4. **Gắn SDK.** Cài `ops-track`, sinh kiểu TypeScript từ tracking plan, gắn `data-track` cho nút và form quan trọng, gọi `identify` khi đăng nhập và `group` khi biết đơn vị.
5. **Đường dữ liệu.** Đăng ký `system_id` và khóa ghi trong Hub; trỏ SDK về Worker `collect` trên cùng tên miền với app.
6. **Mô hình chỉ số.** Khai báo phễu, tính năng chủ chốt và North Star của app trong cấu hình Hub để cron tính hằng ngày.
7. **Dashboard.** App tự hiện trong trang Hành vi người dùng của Hub; thêm khối riêng nếu câu hỏi ở bước 1 cần.
8. **Chất lượng và quản trị.** Test sự kiện trong CI, kiểm chất lượng hằng ngày, rà tracking plan mỗi quý, điều khoản dữ liệu trong hợp đồng.

## Chọn công cụ

Số liệu chốt ngày 21/11/2026. Trước khi đề xuất cho khách, tra lại trang chính thức vì hạn mức và giấy phép đổi thường xuyên.

| Vai | Mặc định | Ghi chú |
|---|---|---|
| Lõi thu thập và kho | SDK `ops-track` và Hub trên Cloudflare | Chạy được trên stack sẵn có, không cần máy chủ Docker |
| Khám phá sâu, tùy chọn | PostHog Cloud free | Mỗi tháng 1 triệu sự kiện, 5.000 bản ghi phiên, 1 project, giữ 1 năm; dừng khi hết hạn mức. Chỉ cho app nội bộ hoặc khi khách đồng ý |
| Bản đồ nhiệt, xem lại phiên | Microsoft Clarity | Miễn phí vĩnh viễn. API xuất chỉ 10 lượt mỗi ngày, 1 tới 3 ngày gần nhất, tối đa 1.000 dòng, nên không dùng làm kho. Cần đồng ý; không dùng cho web nhắm người dưới 18 tuổi |
| Quảng cáo và chuyển đổi | GA4 | Chỉ khi khách chạy Google Ads hoặc cần báo cáo marketing quen thuộc. Giới hạn: 25 tham số mỗi sự kiện, giá trị 100 ký tự, 50 custom dimension theo sự kiện, giữ 2 hoặc 14 tháng, xuất BigQuery hằng ngày 1 triệu sự kiện |
| Web analytics tự host | Umami, giấy phép MIT | Khi khách cần web analytics mà chưa nối Hub. Plausible CE là AGPL và cần ClickHouse; Matomo là GPL, bản đồ nhiệt và xem lại phiên là plugin trả phí |
| Product analytics tự host | OpenPanel, giấy phép AGPL | Phương án thay PostHog nếu cần tự host |
| BI trên kho | Metabase hoặc Apache Superset | Khi người không code cần tự kéo báo cáo |
| Không dùng | Snowplow bản từ 2024 | Giấy phép SLULA cấm chạy production khi chưa mua license. Cần thì xem bản fork OpenSnowcat giấy phép Apache 2.0 |

Giấy phép AGPL: nếu sửa mã rồi cung cấp qua mạng cho người khác thì phải công bố mã đã sửa. Mọi công cụ tự host đều qua `kiem-tra-repo` trước khi cài.

## Chuẩn sự kiện

**Đặt tên:** `đối_tượng_hành_động`, động từ thì quá khứ, chữ thường, gạch dưới, tiếng Anh: `deal_stage_changed`, `form_submitted`. Giá trị nằm trong thuộc tính, không nằm trong tên.

**Phong bì bắt buộc:** `event_id` là UUID để chống trùng; `event`; `schema_version`; `occurred_at`; `system_id`; `tenant_id`; `env`; `app_version`; `platform` thuộc web, pwa, android, ios, zalo_mini_app, bot; `anonymous_id`; `user_id` là mã nội bộ; `session_id`; `role`; `actor_type` là user hoặc system; `screen`; `referrer`; `utm`; `device`; `consent`; `properties`. Hub tự thêm `received_at`, quốc gia và vùng từ header Cloudflare, rồi bỏ IP. Phiên tính lại ở Hub theo luật 30 phút không hoạt động.

**Bộ sự kiện chuẩn** mọi app đều có:

- Vòng đời: `app_opened`, `app_updated`, `screen_viewed`
- Tài khoản: `signed_up`, `signed_in`, `signed_out`
- Thao tác: `feature_used`, `search_performed`, `filter_applied`, `export_completed`
- Biểu mẫu: `form_started`, `form_submitted`, `form_error`
- Dữ liệu nghiệp vụ: `record_created`, `record_updated`, `record_deleted` kèm `entity_type`
- AI: `ai_suggestion_shown`, `ai_suggestion_accepted`, `ai_suggestion_edited`, `ai_suggestion_rejected`
- Thông báo: `notification_sent`, `notification_opened`
- Ma sát: `error_shown`, `rage_clicked`, `dead_clicked`, `web_vitals_reported`

**Định danh:** trước đăng nhập chỉ có `anonymous_id`; đăng nhập thì `identify(user_id)` và Hub nối sự kiện cũ; `group(tenant_id)` để đo theo từng khách B2B.

## SDK ops-track

API: `track(event, properties)`, `page()` hoặc `screen()`, `identify(userId, traits)`, `group(tenantId)`, `setConsent({ analytics, replay })`. Gói nằm cạnh `packages/ops-telemetry`, dùng chung khóa ghi và `system_id`. SDK phải:

1. Gửi theo lô 20 sự kiện hoặc 10 giây, dùng `sendBeacon` khi rời trang.
2. Giữ hàng đợi trong IndexedDB khi mất mạng, tối đa 1.000 sự kiện và 7 ngày.
3. Tự thu xem màn hình, lỗi JavaScript, Web Vitals, rage click, nút và form có `data-track`. Không tự bắt mọi cú click, không đọc nội dung ô nhập.
4. Kiểm đồng ý trước khi gửi; chưa đồng ý thì chỉ gửi sự kiện vận hành không định danh.
5. Lọc SĐT, email, số CCCD trên máy trước khi gửi.
6. Sinh kiểu TypeScript từ tracking plan để sai tên hoặc thiếu thuộc tính là lỗi khi build.

App Android và iPhone dùng cùng chuẩn. Zalo Mini App, bot và backend gửi từ phía server. Gửi song song tới PostHog hoặc GA4 làm từ Hub phía server, bật bằng cấu hình theo app; Clarity là thẻ phía trình duyệt, chỉ nạp sau khi có đồng ý.

## Hạ tầng trong Hub

Worker `collect` chạy trên cùng tên miền với app, ví dụ `app.ten-khach.vn/t`, kiểm tracking plan, lọc dữ liệu cá nhân, chống trùng theo `event_id`, gắn đơn vị, bỏ IP, giới hạn kích thước và số lô mỗi phút theo khóa ghi.

| Tầng | Nơi lưu | Giữ |
|---|---|---|
| Thô | R2, `raw/{system_id}/{năm}/{tháng}/{ngày}/{giờ}.ndjson.gz`; lên Workers Paid thì dùng Pipelines ghi bảng Iceberg | 25 tháng hoặc theo hợp đồng |
| Sạch | Workers Analytics Engine, dataset `behavior_events`, index `system_id` | 3 tháng |
| Chỉ số | D1 của Hub, cron 1:00 sáng | Không giới hạn |
| Cách ly | D1, `events_rejected` | 30 ngày |

Bảng chỉ số: `fact_user_day` một dòng cho mỗi người dùng hoạt động mỗi ngày; `agg_day`; `agg_feature_day`; `agg_funnel_day`; `agg_retention_week`; `agg_screen_day`; `dq_day`. Sự kiện lẻ không bao giờ ghi vào D1.

Hạn mức cần nhớ, chốt 21/11/2026: Analytics Engine bản free 100.000 điểm ghi và 10.000 truy vấn mỗi ngày, gói Paid 10 triệu điểm mỗi tháng, hiện chưa bị tính tiền, tối đa 250 điểm mỗi lần chạy Worker. D1 free 5 triệu dòng đọc và 100.000 dòng ghi mỗi ngày, 5 GB. R2 free 10 GB và 1 triệu thao tác ghi mỗi tháng. Pipelines cần gói Paid. Ước lượng: 10 app, mỗi app 200 người mỗi ngày, mỗi người 50 sự kiện là chạm trần free của Analytics Engine; lúc đó lên gói $5.

**Scale đường thu thập**, theo mục Thuật toán và kiến trúc để scale của `kien-truc-he-thong-van-hanh`:

- Worker `collect` không ghi R2 cho từng lô. Một Durable Object cho mỗi `system_id` gom sự kiện, alarm định kỳ ghi một file R2 mỗi giờ, để không đốt hạn mức 1 triệu thao tác ghi mỗi tháng của R2. App lớn chia Durable Object theo `system_id` cộng một mảnh `hash(anonymous_id) % N`.
- Ghi Analytics Engine theo lô, tối đa 250 điểm mỗi lần chạy Worker.
- Chống trùng hai lớp: lọc rẻ bằng tập `event_id` gần đây trong bộ nhớ của Durable Object, rồi chống trùng chính xác khi tính tầng chỉ số.
- Cron tính chỉ số theo từng ngày mới, không tính lại toàn bộ lịch sử; cần sửa thì tính lại đúng khoảng ngày từ tầng thô.
- Đếm chính xác trong D1 và Analytics Engine là mặc định. Chỉ chuyển sang HyperLogLog cho đếm người dùng khác nhau, Count-Min Sketch cho top N, khi truy vấn đếm vượt vài giây hoặc vượt giới hạn đọc.
- Dashboard chỉ đọc bảng đã tính sẵn, không quét sự kiện thô khi có người mở trang.

## Chuyển đổi quảng cáo

App hay web có chạy quảng cáo thì nạp thêm skill `he-ads`. Phần thuộc về đo lường phải có từ lát cắt đầu:

- Sự kiện chuyển đổi như `lead_created`, `purchase`, `signup` lấy từ chuẩn sự kiện chung, không đặt tên riêng cho từng nền tảng.
- Mỗi sự kiện chuyển đổi có `event_id` dùng chung cho pixel trình duyệt và Conversion API phía server để chống đếm đôi.
- SDK `ops-track` lưu UTM và mã click `gclid`, `fbclid`, `ttclid` khi người dùng vào trang, gắn vào lead khi tạo.
- Chỉ gửi sang nền tảng quảng cáo khi người dùng đồng ý; email và số điện thoại chuẩn hóa rồi băm SHA-256.
- Hub đo tỷ lệ sự kiện server khớp trình duyệt; sự kiện chuyển đổi ngừng về là cảnh báo P1.

## Dashboard hành vi người dùng

Trang trong Hub, cạnh trang giám sát, React với thư viện chart Mebius. Bộ lọc: app, đơn vị, khoảng ngày, nền tảng, vai trò, phiên bản app. Thứ tự khối:

1. Chỉ số tổng: DAU, MAU, DAU chia MAU, người dùng mới, phiên trung vị, mỗi số so kỳ trước.
2. Người dùng hoạt động 90 ngày, chia mới và quay lại.
3. Giữ chân theo tuần, bảng cohort.
4. Phễu theo app, kèm tỷ lệ rơi.
5. Chấp nhận tính năng.
6. Màn hình và đường đi, chỗ thoát.
7. Ma sát: lỗi, rage click, form lỗi, tốc độ trang.
8. AI trong app: tỷ lệ gợi ý được giữ nguyên, bị sửa, bị bỏ theo task.
9. Phân khúc theo vai trò, nền tảng, đơn vị.
10. Sức khỏe dữ liệu, luôn hiện.

Định nghĩa thống nhất: người dùng hoạt động có ít nhất một sự kiện với `actor_type` là user, không tính `app_opened` chạy nền; phiên ngắt sau 30 phút; người mới là ngày đầu tiên của `user_key`; chấp nhận tính năng là dùng ít nhất 2 lần trong 14 ngày. Số theo ngày đọc từ D1, 48 giờ gần nhất đọc từ Analytics Engine. Mỗi biểu đồ có nút xem định nghĩa và xuất CSV. Khách xem phần của mình qua đường dẫn chỉ đọc giới hạn theo `tenant_id`. Thứ Hai mỗi tuần bot Telegram gửi 5 con số của từng app.

## Quyền riêng tư và hợp đồng

- Việt Nam áp dụng Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP từ 01/01/2026. Luôn khuyên xác nhận điều khoản cụ thể với luật sư.
- App cho công ty khác: họ quyết định mục đích, Sao xử lý thay họ. Hợp đồng ghi mục đích, loại dữ liệu, nơi lưu, thời hạn giữ, quyền xuất và xóa, xử lý khi kết thúc. Dùng dữ liệu gộp ẩn danh của nhiều khách cho mục đích riêng của Sao phải được ghi rõ và đồng ý; không có thì dữ liệu của khách nào chỉ phục vụ khách đó.
- Hub trên Cloudflare có thể lưu ngoài Việt Nam, nên xét nghĩa vụ đánh giá tác động chuyển dữ liệu ra nước ngoài.
- Hub xuất, xóa, bàn giao được theo từng `tenant_id` và từng `user_key`.
- App cho khách cuối có banner đồng ý; xem lại phiên và bản đồ nhiệt cần đồng ý riêng. App nội bộ thông báo rõ cho nhân sự hệ thống ghi gì, dùng để làm gì.
- Không thu nội dung ô nhập, mật khẩu, IP, tọa độ chính xác, nội dung tin nhắn.

## Chất lượng dữ liệu

- Khi build: CI kiểm `tracking-plan.json`; test luồng chính khẳng định đúng sự kiện với đúng thuộc tính.
- Khi nhận: kiểm schema, chống trùng, cách ly sự kiện sai.
- Mỗi ngày: lượng sự kiện so trung vị 7 ngày, giảm quá 50% hoặc tăng quá 3 lần thì báo P2 qua Telegram; tỷ lệ rỗng thuộc tính bắt buộc; trùng; trễ trên 24 giờ; tên lạ.
- Sau phát hành: bản mới không có sự kiện trong 2 giờ đầu thì báo P2.
- Đổi schema phá vỡ thì tăng `schema_version`, nhận song song bản cũ 30 ngày. Mỗi quý bỏ sự kiện không dùng.

## Bàn giao và cổng phát hành

Build Brief có phần đo hành vi: câu hỏi, khung chỉ số, North Star, tracking plan, phễu và tính năng chủ chốt, đồng ý, thời hạn giữ, điều khoản dữ liệu nếu là app cho khách.

Không phát hành khi chưa: `tracking-plan.json` hợp lệ; test sự kiện luồng chính xanh; sự kiện đã về Hub và hiện trên dashboard; khối sức khỏe dữ liệu xanh; banner đồng ý hoạt động nếu là app cho khách cuối.

## Tự kiểm tài liệu

Lần đầu dùng skill trong một phiên mới mà việc đụng tới chọn công cụ hoặc hạn mức, tra lại: hạn mức free của PostHog, giới hạn GA4, giá Analytics Engine, D1, R2, Pipelines, và giấy phép của công cụ mã nguồn mở sắp dùng. Báo Sao một hai dòng nếu có thay đổi.

## Kho kiến thức

Skill này giữ luật đo lường. So sánh công cụ, giới hạn nền tảng, ví dụ và nguồn nằm ở kho kiến thức, có hai bản giống nhau, đọc theo thứ tự:

1. **GitHub, ưu tiên.** File kiến thức nằm trong thư mục `kien-thuc/` của các repo công cụ (không còn thư mục con, tên file giữ nguyên). Tra bảng "Vị trí file kiến thức" trong `docs/nang-luc-skill.md` của repo `nguyensaovecom/sao-home` để biết file ở repo nào. Trong Claude Code thì `git pull` bản clone ở `D:\Hộp đồ nghề Claude\<repo>` rồi đọc file.
2. **Google Drive, dự phòng.** Thư mục "Kho kiến thức hệ thống", mã `1Q-OWl6FXosGMHnWhEWYxnbOKfMF9TW3O`. Tìm Google Doc theo tên rồi đọc.
3. Không đọc được cả hai thì làm theo skill và nói rõ với Sao là chưa đọc được kho.

| Khi làm việc này | Mở file |
| --- | --- |
| Chọn công cụ, chuẩn sự kiện, SDK, ba tầng lưu, dashboard, quyền riêng tư, hợp đồng dữ liệu với khách | `03-do-luong-hanh-vi-va-du-lieu-ve-hub.md` |
| Scale đường thu thập, hạn mức Analytics Engine, D1, R2 | `04-thuat-toan-va-kien-truc-scale.md` |
| Cảnh báo khi dữ liệu ngừng về, Hub chung với giám sát | `02-quan-tri-rui-ro-va-hub-giam-sat.md` |

**Luật cập nhật, mặc định cho mọi lần.** Khi Sao giao nhiệm vụ hay kiến thức mới cần đưa vào skill hoặc tài liệu, làm theo `sao-home/docs/cap-nhat-skill.md`: sửa đúng skill và đúng file `kien-thuc/` trong repo GitHub của bộ đồ nghề, cập nhật sổ năng lực, commit, Sao quyết push. Không cập nhật thẻ skill trên claude.ai hay Google Doc trên Drive nữa; bản Drive chỉ còn là bản dự phòng để đọc. Kho không bao giờ chứa key, mật khẩu, token hay dữ liệu cá nhân của khách.

## Bộ skill liên kết

**Luật bắt buộc: 5 skill lõi `kien-truc-he-thong-van-hanh`, `build-app-van-hanh`, `he-thiet-ke-giao-dien`, `do-luong-hanh-vi` (Hubdata), `bao-mat-stress-test` luôn được nạp cùng nhau** cho mọi task thiết kế, xây, sửa, nâng cấp hay audit một app hoặc hệ thống, dù Sao chỉ nhắc tới một skill. Khi skill này được gọi trong một task như vậy, nạp cả bộ ngay đầu task.

| Skill | Nạp khi |
|---|---|
| `kien-truc-he-thong-van-hanh` | Thiết kế câu hỏi, cây chỉ số, hub dữ liệu, Blueprint; Hub giám sát và cảnh báo Telegram dùng chung |
| `build-app-van-hanh` | Gắn SDK, dựng Worker `collect`, cron, dashboard |
| `kiem-tra-repo` | Trước khi cài SDK hoặc công cụ analytics bên ngoài |
| `crm-zalo` | App là CRM: phễu lead và deal dùng chung chuẩn sự kiện này |

## Cách trình bày

Viết tiếng Việt dễ hiểu, thuật ngữ tiếng Anh dùng trực tiếp, không viết tiếng Việt kèm tiếng Anh trong ngoặc. Kế hoạch đo và tracking plan giao dưới dạng trang chỉnh sửa được, không giao file Sheet. Mở đầu bằng kết luận: đo để trả lời câu hỏi nào, thu tối thiểu những gì, chi phí bao nhiêu.

## Lằn ranh không vượt

- Không gom dữ liệu người dùng của công ty khác về Hub khi chưa có hợp đồng và thông báo tới người dùng.
- Không theo dõi lén nhân sự, không xem lại phiên khi chưa có đồng ý, không theo dõi trẻ em.
- Không dùng fingerprint thiết bị hay cách lách trình chặn theo dõi để nhận diện người đã từ chối.
- Không đưa dữ liệu cá nhân vào thuộc tính sự kiện.