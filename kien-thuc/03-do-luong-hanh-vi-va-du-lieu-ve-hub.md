# Đo lường hành vi người dùng và hạ tầng dữ liệu về Hub

Cập nhật: 21/11/2026 · Nguồn gốc: Docs https://claude.ai/artifact/Q4n1SYYRTL79cvcrxpBMNX  
Dùng cho skill: do-luong-hanh-vi, build-app-van-hanh, kien-truc-he-thong-van-hanh

## Kết luận

Dữ liệu hành vi phải là tài sản của bạn, nên nguồn sự thật phải nằm trong Hub. Không để nó nằm trong GA4 hay một SaaS nào. Mọi app dùng chung một SDK theo dõi do bạn sở hữu, gửi sự kiện theo một chuẩn chung về Hub trên Cloudflare. Các công cụ miễn phí chỉ là nơi nhận thêm khi cần tính năng mà Hub chưa có. Chi phí nền khoảng $5 mỗi tháng cho gói Workers Paid khi số app tăng, còn lại nằm trong hạn mức miễn phí.

Bộ chọn đề xuất:

| Vai | Chọn | Vì sao |
| --- | --- | --- |
| Thu thập | SDK riêng `ops-track`, theo mô hình track, page, identify, group | Một chuẩn cho mọi app, dữ liệu không phụ thuộc nhà cung cấp nào |
| Nhận và kiểm | Worker `collect` trong Hub | Kiểm schema, lọc dữ liệu cá nhân, chống trùng, tách theo đơn vị |
| Kho thô lâu dài | R2, file theo giờ | Rẻ, giữ được nhiều năm, đọc lại được bằng DuckDB |
| Truy vấn nhanh | Workers Analytics Engine | Dashboard gần thời gian thực, giữ 3 tháng |
| Chỉ số đã tính | D1 của Hub | DAU, phễu, giữ chân theo ngày, giữ vô hạn |
| Dashboard | Trang Hành vi người dùng trong Hub | Cùng nơi với giám sát hệ thống, cùng bộ lọc theo app và đơn vị |
| Khám phá sâu, tùy chọn | PostHog Cloud bản free | Phễu, đường đi, xem lại phiên mà không phải tự dựng |
| Bản đồ nhiệt, tùy chọn | Microsoft Clarity | Miễn phí, chỉ bật khi có đồng ý |
| Quảng cáo và đo chuyển đổi | GA4 | Chỉ khi khách chạy Google Ads hoặc cần báo cáo marketing quen thuộc |

Tránh Snowplow bản mới: từ 2024 giấy phép cấm chạy production nếu không mua license.

Luật quan trọng nhất: đo bắt đầu từ câu hỏi kinh doanh, không bắt đầu từ việc bắt mọi cú click. Mỗi app có một tracking plan ghi rõ sự kiện nào trả lời câu hỏi nào. Sự kiện không có trong plan thì Hub không nhận vào kho chính.

Với app làm cho công ty khác: dữ liệu người dùng của họ thuộc về họ. Bạn chỉ được gom về Hub khi hợp đồng ghi rõ vai trò xử lý dữ liệu, phạm vi và thời hạn, và khi chính sách quyền riêng tư của họ đã thông báo cho người dùng. Mục Quyền riêng tư nói rõ cách làm.

## GA4 bản miễn phí

GA4 mạnh về marketing và quảng cáo, yếu khi làm kho dữ liệu hành vi lâu dài. Dữ liệu chi tiết chỉ giữ tối đa 14 tháng, và các giới hạn cấu hình khiến nó không hợp làm nơi chứa chung cho nhiều app, nhiều khách.

| Giới hạn bản standard | Con số | Ảnh hưởng tới bạn |
| --- | --- | --- |
| [Tham số mỗi sự kiện](https://support.google.com/analytics/answer/9267744) | 25 | Sự kiện nghiệp vụ nhiều thuộc tính phải cắt bớt |
| Độ dài giá trị tham số | 100 ký tự, trừ vài trường trang | Không chứa được nội dung dài |
| Tên sự kiện riêng của app | 500 cho luồng dữ liệu app; web không giới hạn | Đủ dùng |
| User property | 25 | Đủ cho vai trò, gói, đơn vị |
| [Custom dimension theo sự kiện](https://support.google.com/analytics/answer/11202874) | 50 | Tham số không đăng ký làm dimension thì không lọc được trong báo cáo |
| Thời gian giữ dữ liệu | 2 hoặc 14 tháng | Không so được năm này với năm trước ở mức chi tiết |
| Xuất sang BigQuery hằng ngày | 1 triệu sự kiện mỗi ngày; xuất streaming không giới hạn | Là cách duy nhất giữ dữ liệu thô lâu dài, nhưng đặt dữ liệu ở Google Cloud |

Khi nào vẫn dùng GA4: website bán hàng chạy Google Ads cần đẩy chuyển đổi về Ads; khách đã quen đọc báo cáo GA4; cần so kênh marketing với các nguồn Google có sẵn. Khi đó SDK `ops-track` gửi song song cùng một sự kiện tới cả Hub và GA4, với tên sự kiện giữ nguyên. Hub vẫn là nguồn sự thật, GA4 là bản sao phục vụ quảng cáo.

## So sánh nền tảng miễn phí và mã nguồn mở

Không công cụ nào vừa miễn phí, vừa gom được nhiều app của nhiều khách về một kho của bạn, vừa chạy được trên Cloudflare. Các bản tự host đều cần máy chủ chạy Docker, tức là thêm một thứ phải trông. Vì vậy Hub tự xây làm lõi, còn các công cụ dưới đây chỉ dùng đúng chỗ mạnh của chúng.

| Công cụ | Loại | Giấy phép | Miễn phí tới đâu | Vai trong hệ của bạn |
| --- | --- | --- | --- | --- |
| [PostHog](https://posthog.com/pricing) | Product analytics, xem lại phiên, feature flag | Mã nguồn mở, lõi MIT | Cloud mỗi tháng 1 triệu sự kiện, 5.000 bản ghi phiên; 1 project, giữ 1 năm; dừng khi hết hạn mức chứ không tự tính tiền | Đích phụ cho app nội bộ của bạn khi cần khám phá phễu, đường đi, xem lại phiên |
| [Microsoft Clarity](https://learn.microsoft.com/en-us/clarity/setup-and-installation/about-clarity) | Bản đồ nhiệt, xem lại phiên | Đóng | Miễn phí vĩnh viễn; [API xuất](https://learn.microsoft.com/en-us/clarity/setup-and-installation/clarity-data-export-api) chỉ 10 lượt mỗi ngày, 1 tới 3 ngày gần nhất, tối đa 1.000 dòng | Xem người dùng vướng ở đâu trên giao diện. Không dùng làm kho, không dùng cho web nhắm người dưới 18 tuổi |
| Umami | Web analytics | MIT | Tự host không giới hạn, Node.js với PostgreSQL | Thay thế GA4 gọn nhẹ cho web marketing nếu chưa có Hub |
| Plausible Community Edition | Web analytics | AGPL-3.0 | Tự host; cloud từ $9 mỗi tháng | Giống Umami, nặng hơn vì cần ClickHouse |
| Matomo | Web analytics đầy đủ | GPL-3.0 | Tự host; bản đồ nhiệt và xem lại phiên là plugin trả phí kể cả khi tự host; cần khoảng 2 GB RAM | Chỉ khi khách đòi công cụ giống GA4 và có máy chủ riêng |
| OpenPanel | Web và product analytics, phễu, cohort | AGPL-3.0 | Tự host đủ tính năng như bản cloud | Phương án thay PostHog nếu sau này cần tự host product analytics |
| Snowplow | Đường ống thu thập sự kiện | SLULA từ 2024 | [Cấm chạy production](https://docs.snowplow.io/docs/resources/limited-use-license-faq/) nếu không mua license | Không dùng. Nếu cần thì xem bản fork OpenSnowcat giấy phép Apache 2.0 |
| Metabase, Apache Superset | BI trên kho có sẵn | Mã nguồn mở | Tự host | Khi cần cho người không code tự kéo báo cáo từ kho của Hub |

Hạ tầng Cloudflare cho Hub, trong hạn mức miễn phí hoặc gói $5:

| Dịch vụ | Miễn phí | Gói Workers Paid |
| --- | --- | --- |
| [Workers Analytics Engine](https://developers.cloudflare.com/analytics/analytics-engine/pricing/) | 100.000 điểm ghi và 10.000 truy vấn mỗi ngày; hiện Cloudflare chưa tính tiền | 10 triệu điểm ghi mỗi tháng |
| [D1](https://developers.cloudflare.com/d1/platform/pricing/) | 5 triệu dòng đọc, 100.000 dòng ghi mỗi ngày, 5 GB | 50 triệu dòng ghi mỗi tháng |
| [R2](https://developers.cloudflare.com/r2/pricing/) | 10 GB, 1 triệu thao tác ghi mỗi tháng, không phí tải ra | Theo dung lượng |
| [Pipelines](https://developers.cloudflare.com/pipelines/platform/pricing/) | Cần gói Paid | Nhận vào miễn phí, 50 GB ghi ra mỗi tháng, ghi thẳng thành bảng Iceberg trên R2 |

Ước lượng: một app 200 người dùng mỗi ngày, mỗi người 50 sự kiện, là 10.000 sự kiện mỗi ngày. Mười app như vậy chạm trần 100.000 điểm mỗi ngày của Analytics Engine, lúc đó nên lên gói $5.

## Khung chỉ số

Mỗi app bắt đầu bằng 3 tới 5 câu hỏi mà người ra quyết định cần trả lời, rồi mới chọn sự kiện. Đi theo chuỗi Mục tiêu, Tín hiệu, Chỉ số: mục tiêu là điều muốn đạt, tín hiệu là hành vi cho thấy đang đạt, chỉ số là cách đếm tín hiệu đó. Chỉ số nào không dẫn tới một quyết định thì bỏ.

Bạn xây hai loại app, nên dùng hai khung:

- **App vận hành nội bộ** như MiniCRM, ZaloCRM, tool quản trị: dùng khung HEART của Google. Câu hỏi gốc là nhân sự có thật sự dùng không, và dùng có nhanh hơn không.
- **App cho khách hàng cuối** như minigame, web bán hàng, app video: dùng phễu AARRR, gồm Thu hút, Kích hoạt, Giữ chân, Giới thiệu, Doanh thu.

| HEART | Câu hỏi | Chỉ số mẫu cho MiniCRM |
| --- | --- | --- |
| Happiness, hài lòng | Người dùng có thấy dễ dùng không | Điểm khảo sát 1 câu trong app mỗi tháng |
| Engagement, gắn bó | Họ dùng sâu tới đâu | Số deal được cập nhật mỗi sale mỗi ngày; DAU chia MAU |
| Adoption, chấp nhận | Tính năng mới có được dùng không | Tỷ lệ sale dùng tính năng nhắc follow trong 14 ngày đầu |
| Retention, giữ chân | Họ có quay lại không | Tỷ lệ người còn dùng ở tuần 4 theo cohort |
| Task success, hoàn thành việc | Việc có xong nhanh và đúng không | Thời gian từ lead mới tới lần liên hệ đầu; tỷ lệ form lỗi; tỷ lệ gợi ý AI được giữ nguyên |

Mỗi app có thêm một **North Star**, là con số duy nhất phản ánh giá trị người dùng nhận được. Ví dụ: MiniCRM là số deal được xử lý đúng hạn mỗi tuần; minigame là số người chơi xong và để lại thông tin; app video là số video được xuất bản mỗi tuần.

Bộ chỉ số nền Hub tự tính cho mọi app, không cần cấu hình: DAU, WAU, MAU, tỷ lệ DAU chia MAU, số phiên, độ dài phiên trung vị, người mới và người quay lại, giữ chân theo tuần, màn hình xem nhiều nhất, tỷ lệ lỗi giao diện, tốc độ trang.

## Chuẩn sự kiện chung cho mọi app

Mọi app gửi cùng một phong bì sự kiện, chỉ khác phần `properties`. Nhờ vậy một truy vấn DAU hay giữ chân chạy được cho mọi app, mọi khách, mà không phải viết lại.

**Đặt tên:** `đối_tượng_hành_động`, động từ thì quá khứ, chữ thường, nối bằng gạch dưới, tiếng Anh. Ví dụ `deal_stage_changed`, `form_submitted`, `video_exported`. Không đưa giá trị vào tên: dùng `button_clicked` với `button: "save"` chứ không dùng `save_button_clicked`.

```json
{
  "event_id": "0193f2c4-...",           // UUID do SDK tạo, dùng chống trùng
  "event": "deal_stage_changed",
  "schema_version": 2,
  "occurred_at": "2026-11-21T04:12:09.120Z", // giờ trên máy người dùng
  "system_id": "nec-minicrm", "tenant_id": "nec", "env": "prod",
  "app_version": "1.8.3", "platform": "pwa",  // web | pwa | android | ios | zalo_mini_app | bot
  "anonymous_id": "a_7f3c...",          // sinh lần đầu mở app, lưu trên máy
  "user_id": "u_1042",                  // mã nội bộ, không bao giờ là SĐT hay email
  "session_id": "s_...", "role": "sale", "actor_type": "user",
  "screen": "/deals/:id", "referrer": "...",
  "utm": { "source": "zalo_oa", "medium": "message", "campaign": "winback_11" },
  "device": { "os": "Android 15", "browser": "Chrome 131", "screen": "412x915" },
  "consent": { "analytics": true, "replay": false },
  "properties": { "deal_id": "d_88", "from_stage": "contacted", "to_stage": "quoted", "value_vnd": 45000000 }
}
```

Hub tự thêm `received_at`, quốc gia và vùng từ header của Cloudflare, rồi bỏ IP. Phiên được tính lại ở Hub theo luật 30 phút không hoạt động.

**Bộ sự kiện chuẩn**, app nào cũng có, SDK tự gửi phần lớn:

| Nhóm | Sự kiện | Tự động |
| --- | --- | --- |
| Vòng đời | `app_opened`, `app_updated`, `screen_viewed` | Có |
| Tài khoản | `signed_up`, `signed_in`, `signed_out` | Gọi khi đăng nhập |
| Thao tác | `feature_used`, `search_performed`, `filter_applied`, `export_completed` | Gắn thuộc tính `data-track` trên nút |
| Biểu mẫu | `form_started`, `form_submitted`, `form_error` | Có, với form đánh dấu |
| Dữ liệu nghiệp vụ | `record_created`, `record_updated`, `record_deleted` kèm `entity_type` | Gọi từ tầng dữ liệu |
| AI | `ai_suggestion_shown`, `ai_suggestion_accepted`, `ai_suggestion_edited`, `ai_suggestion_rejected` | Gọi từ thành phần hiện gợi ý |
| Thông báo | `notification_sent`, `notification_opened` | Gọi từ bot và push |
| Ma sát | `error_shown`, `rage_clicked`, `dead_clicked`, `web_vitals_reported` | Có |

Nhóm AI nối thẳng với khung quản trị rủi ro: tỷ lệ gợi ý bị sửa hay bị bỏ là thước đo chất lượng model từ phía người dùng.

**Định danh**

- Chưa đăng nhập: chỉ có `anonymous_id`. Đăng nhập: SDK gọi `identify(user_id)`, Hub nối mọi sự kiện cũ của `anonymous_id` đó vào người dùng.
- `group(tenant_id)` gắn người dùng với công ty hoặc chi nhánh, để đo theo từng khách B2B.
- `user_id` là mã nội bộ. SĐT, email, tên thật nằm trong CRM, không nằm trong dữ liệu hành vi.

**Tracking plan dưới dạng code.** Mỗi app có file `tracking-plan.json` trong repo: mỗi sự kiện có mô tả, câu hỏi nó trả lời, người sở hữu, JSON Schema cho `properties`, và phiên bản. Hub đọc file này để kiểm từng sự kiện; SDK dùng nó để sinh kiểu TypeScript, nên gõ sai tên sự kiện là lỗi ngay khi build.

## Kiến trúc thu thập về Hub

Một cửa nhận duy nhất cho mọi app, dùng chung Hub với phần giám sát hệ thống. App chỉ gọi SDK; mọi việc kiểm, lọc, lưu và tính đều nằm ở Hub, nên đổi cách lưu hay thêm đích không phải phát hành lại app.

> [Sơ đồ xem ở bản Docs https://claude.ai/artifact/Q4n1SYYRTL79cvcrxpBMNX: Đường đi của sự kiện · 4 nguồn, 1 cửa nhận, 3 tầng lưu, 3 đầu ra]

Sự kiện đi từ trên xuống và không quay ngược. Tầng thô trên R2 là bản gốc; mọi tầng phía dưới đều tính lại được từ đó.

SDK `ops-track` cần làm đúng 6 việc:

1. **Gửi theo lô.** Gom 20 sự kiện hoặc 10 giây, gửi bằng `sendBeacon` khi người dùng rời trang. Không làm chậm giao diện.
2. **Không mất khi mất mạng.** Giữ hàng đợi trong IndexedDB, gửi bù khi có mạng, tối đa 1.000 sự kiện và 7 ngày.
3. **Tự thu phần chuẩn.** Xem màn hình, lỗi JavaScript, tốc độ trang theo Web Vitals, rage click, nút và form có thuộc tính `data-track`. Không tự bắt mọi cú click.
4. **Tôn trọng đồng ý.** Đọc trạng thái đồng ý trước khi gửi; chưa đồng ý thì chỉ gửi sự kiện vận hành không định danh.
5. **Lọc dữ liệu cá nhân ngay trên máy** trước khi gửi; Hub lọc thêm một lần nữa.
6. **Kiểu TypeScript sinh từ tracking plan**, nên sai tên hoặc thiếu thuộc tính là lỗi khi build.

Worker `collect` chạy trên cùng tên miền với app, ví dụ `app.ten-khach.vn/t`, để không bị trình chặn quảng cáo loại như một dịch vụ theo dõi bên thứ ba. Mỗi app có một khóa ghi riêng chỉ được ghi, không được đọc. Worker giới hạn kích thước lô và số lô mỗi phút theo khóa, đúng theo khung quản trị rủi ro.

## Kho dữ liệu trong Hub

Dữ liệu đi qua ba tầng. Tầng thô không bao giờ bị sửa, nên tính sai ở tầng trên thì luôn tính lại được. Đây là cơ sở dữ liệu bạn muốn giữ dùng lâu dài.

| Tầng | Nơi lưu | Giữ bao lâu | Dùng cho |
| --- | --- | --- | --- |
| Thô | R2: `raw/{system_id}/{năm}/{tháng}/{ngày}/{giờ}.ndjson.gz`. Lên gói Paid thì dùng Pipelines ghi thành bảng Iceberg | Mặc định 25 tháng, theo hợp đồng từng khách | Tính lại, phân tích sâu bằng DuckDB, huấn luyện về sau |
| Sạch | Workers Analytics Engine, dataset `behavior_events`, index là `system_id` | 3 tháng | Dashboard gần thời gian thực, phễu và đường đi tùy biến |
| Chỉ số | D1 của Hub, cron 1:00 sáng mỗi ngày | Không giới hạn | DAU, giữ chân, phễu theo ngày, so năm này với năm trước |
| Cách ly | D1, bảng `events_rejected` | 30 ngày | Sự kiện sai schema hoặc ngoài tracking plan, chờ sửa |

Các bảng chỉ số trong D1:

```sql
-- Một dòng cho mỗi người dùng hoạt động mỗi ngày: nền của DAU, MAU và giữ chân
fact_user_day(system_id, tenant_id, day, user_key, platform, role,
  events, sessions, active_sec, first_seen_day)

-- Tổng theo ngày cho mỗi app và mỗi đơn vị
agg_day(system_id, tenant_id, day, dau, new_users, sessions, median_session_sec,
  events, errors, rage_clicks, form_errors, ai_shown, ai_accepted, ai_edited, ai_rejected)

agg_feature_day(system_id, tenant_id, day, feature, users, uses)
agg_funnel_day(system_id, funnel_id, day, step_no, users)
agg_retention_week(system_id, tenant_id, cohort_week, week_no, users)
agg_screen_day(system_id, day, screen, views, users, median_load_ms, exits)

-- Sức khỏe dữ liệu
dq_day(system_id, day, received, accepted, rejected, duplicates, late_over_24h, unknown_events)
```

Ví dụ bảng giữ chân theo tuần, tính từ `fact_user_day`:

```sql
WITH first AS (
  SELECT system_id, user_key, MIN(day) AS d0 FROM fact_user_day
  WHERE system_id = ?1 GROUP BY 1, 2)
SELECT strftime('%Y-%W', f.d0) AS cohort_week,
       (julianday(a.day) - julianday(f.d0)) / 7 AS week_no,
       COUNT(DISTINCT a.user_key) AS users
FROM first f JOIN fact_user_day a USING (system_id, user_key)
GROUP BY 1, 2 ORDER BY 1, 2;
```

Với giới hạn ghi 100.000 dòng mỗi ngày của D1 bản free, `fact_user_day` chỉ ghi mỗi người dùng một dòng mỗi ngày, nên đủ cho hàng chục nghìn người dùng hoạt động. Sự kiện lẻ không bao giờ ghi vào D1.

## Dashboard hành vi người dùng

Trang mới nằm trong Hub, cạnh trang giám sát hệ thống, dùng chung bộ lọc theo app và đơn vị. Mỗi khối trả lời đúng một câu hỏi trong khung chỉ số. Khối nào không trả lời được câu hỏi của người xem thì bỏ.

> [Sơ đồ xem ở bản Docs https://claude.ai/artifact/Q4n1SYYRTL79cvcrxpBMNX: Bố cục trang Hành vi người dùng · 1 bộ lọc, 5 chỉ số, 8 khối, 1 khối sức khỏe dữ liệu]

Đọc từ trên xuống: con số tổng, rồi vì sao nó như vậy, rồi chỗ cần sửa. Khối Sức khỏe dữ liệu luôn nằm trên màn hình, vì số liệu sai mà trông đẹp là rủi ro lớn nhất của mọi dashboard.

| Chỉ số | Định nghĩa thống nhất cho mọi app |
| --- | --- |
| Người dùng hoạt động | Có ít nhất một sự kiện do người làm, `actor_type` là `user`, không tính `app_opened` chạy nền |
| Phiên | Chuỗi sự kiện của một người, ngắt khi quá 30 phút không hoạt động |
| Người dùng mới | Ngày hoạt động đầu tiên của `user_key` trong app đó |
| Giữ chân tuần N | Trong nhóm bắt đầu cùng tuần, tỷ lệ còn hoạt động ở tuần thứ N |
| Chấp nhận tính năng | Người dùng tính năng ít nhất 2 lần trong 14 ngày, chia cho người dùng hoạt động |
| Gợi ý AI được giữ nguyên | `ai_suggestion_accepted` chia cho `ai_suggestion_shown` |

Cách dựng: React với thư viện chart Mebius như các dashboard khác của bạn. Số theo ngày đọc từ bảng D1; 48 giờ gần nhất đọc từ Analytics Engine để thấy ngay sau khi phát hành. Mỗi biểu đồ có nút xem định nghĩa và xuất CSV. Khách được xem phần của mình qua đường dẫn chỉ đọc giới hạn theo `tenant_id`. Thứ Hai mỗi tuần, bot Telegram gửi bản tin 5 con số của từng app.

## Quyền riêng tư, đồng ý và chất lượng dữ liệu

Gom dữ liệu từ app của công ty khác về Hub của bạn là hợp pháp và bền vững chỉ khi có hợp đồng và có thông báo tới người dùng. Việt Nam áp dụng Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP từ 01/01/2026. Phần dưới đây là nguyên tắc thiết kế, bạn nên xác nhận điều khoản cụ thể với luật sư.

**Vai trò và hợp đồng**

- App của bạn: bạn là bên quyết định mục đích xử lý dữ liệu.
- App làm cho công ty khác: họ là bên quyết định, bạn là bên xử lý thay họ. Hợp đồng cần ghi mục đích, loại dữ liệu, nơi lưu, thời hạn giữ, quyền xuất và xóa, và việc xử lý khi kết thúc hợp đồng.
- Muốn dùng dữ liệu gộp, đã ẩn danh, của nhiều khách cho mục đích riêng như so sánh ngành: phải ghi rõ trong hợp đồng và được khách đồng ý. Không có thì dữ liệu của khách nào chỉ phục vụ khách đó.
- Hub lưu trên Cloudflare, có thể ngoài Việt Nam, nên phải xét nghĩa vụ đánh giá tác động chuyển dữ liệu ra nước ngoài.
- Hub làm được ba việc theo từng `tenant_id` và từng `user_key`: xuất, xóa, và bàn giao toàn bộ khi kết thúc hợp đồng.

**Đồng ý và giới hạn thu thập**

- App cho khách cuối có banner đồng ý. Khi chưa đồng ý, SDK chỉ gửi sự kiện vận hành không định danh, như lỗi và tốc độ trang. Xem lại phiên và bản đồ nhiệt luôn cần đồng ý riêng.
- App nội bộ: nhân sự được thông báo rõ hệ thống ghi nhận gì và dùng để làm gì. Không dùng dữ liệu hành vi để giám sát lén.
- Không bao giờ thu: nội dung ô nhập, mật khẩu, IP, tọa độ chính xác, nội dung tin nhắn. SDK và Hub đều có bộ lọc SĐT, email, số CCCD; giá trị bị lọc được thay bằng mã và đếm vào báo cáo chất lượng.
- Không theo dõi web hoặc app nhắm người dưới 18 tuổi bằng công cụ xem lại phiên.

**Chất lượng dữ liệu**

Dữ liệu sai mà không ai biết còn nguy hiểm hơn không có dữ liệu, vì nó dẫn tới quyết định sai.

- **Khi build:** test CI kiểm `tracking-plan.json` hợp lệ; test luồng chính khẳng định đúng sự kiện được gửi với đúng thuộc tính.
- **Khi nhận:** Hub kiểm schema, chống trùng theo `event_id`, đưa sự kiện sai vào vùng cách ly.
- **Mỗi ngày:** so lượng sự kiện từng app với trung vị 7 ngày. Giảm quá 50% hoặc tăng quá 3 lần thì báo P2 qua Telegram, dùng chung bộ cảnh báo của Hub giám sát. Thêm các kiểm tra: tỷ lệ rỗng của thuộc tính bắt buộc, tỷ lệ trùng, sự kiện tới trễ trên 24 giờ, tên sự kiện lạ.
- **Sau mỗi bản phát hành:** bản app mới không có sự kiện trong 2 giờ đầu là dấu hiệu SDK hỏng, báo P2.
- **Đổi schema:** thay đổi phá vỡ thì tăng `schema_version` và Hub nhận song song bản cũ 30 ngày.
- **Mỗi quý:** rà tracking plan, bỏ sự kiện không dùng cho câu hỏi nào.

## Lộ trình triển khai

Làm trên một app thật trước, rồi nhân ra. Phần thu thập dùng chung Worker và bộ cảnh báo với Hub giám sát, nên hai việc này nên dựng cùng một đợt.

1. **Tuần 1: Đường thu thập.** SDK `ops-track` cho web và PWA, Worker `collect`, ghi R2 và Analytics Engine, `tracking-plan.json` cho app đầu tiên.
2. **Tuần 1 tới 2: Tầng chỉ số và kiểm chất lượng.** Cron tính bảng D1, kiểm chất lượng hằng ngày, cảnh báo qua bot Telegram của Hub.
3. **Tuần 2: Dashboard bản 1.** Trang Tổng quan, Giữ chân, Màn hình, Ma sát, Sức khỏe dữ liệu.
4. **Tuần 3: Phễu, tính năng, AI.** Cấu hình phễu theo app, bảng chấp nhận tính năng, chỉ số gợi ý AI, nối định danh trước và sau đăng nhập.
5. **Tuần 4: Nhân rộng.** Nối app thứ hai và thứ ba; thành phần banner đồng ý dùng chung; mẫu điều khoản xử lý dữ liệu cho hợp đồng với khách.
6. **Tùy chọn theo từng app:** bật gửi song song tới PostHog, GA4 hoặc Clarity bằng cấu hình, không sửa code.

Khi bạn muốn bắt tay vào, mình có thể viết SDK, Worker thu thập và trang dashboard theo đúng thiết kế này, bắt đầu từ một app bạn chọn.

## Nguồn

- [Google Analytics: giới hạn thu thập sự kiện](https://support.google.com/analytics/answer/9267744)
- [Google Analytics: giới hạn cấu hình property](https://support.google.com/analytics/answer/11202874)
- [PostHog: bảng giá và hạn mức miễn phí](https://posthog.com/pricing)
- [Microsoft Clarity: giới thiệu](https://learn.microsoft.com/en-us/clarity/setup-and-installation/about-clarity) · [Data Export API](https://learn.microsoft.com/en-us/clarity/setup-and-installation/clarity-data-export-api)
- [Snowplow: Limited Use License FAQ](https://docs.snowplow.io/docs/resources/limited-use-license-faq/) · [OpenSnowcat](https://github.com/opensnowcat)
- [OpenPanel: công cụ analytics mã nguồn mở theo giấy phép](https://openpanel.dev/articles/open-source-web-analytics)
- [WZ-IT: so sánh Plausible, Umami, Matomo 2026](https://wz-it.com/en/blog/plausible-umami-matomo-comparison/)
- [PostHog: công cụ analytics mã nguồn mở](https://posthog.com/compare/best-open-source-analytics-tools)
- [Cloudflare: Analytics Engine pricing](https://developers.cloudflare.com/analytics/analytics-engine/pricing/) · [Analytics Engine limits](https://developers.cloudflare.com/analytics/analytics-engine/limits/) · [D1 pricing](https://developers.cloudflare.com/d1/platform/pricing/) · [R2 pricing](https://developers.cloudflare.com/r2/pricing/) · [Pipelines pricing](https://developers.cloudflare.com/pipelines/platform/pricing/)
- Tài liệu liên quan: [Khung quản trị rủi ro hệ thống](https://claude.ai/artifact/2xUwgRhPnGJSjgksnYhiY2) · [API AI miễn phí](https://claude.ai/artifact/WiBMWqzJ5g2hbYAfiwJdCp)
