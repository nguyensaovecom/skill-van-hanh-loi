# Kết nối MCP, CLI và API cho mọi hệ thống Sao xây

Cập nhật: 22/11/2026 · Hệ chuyên môn: Build app
Dùng cho skill: ket-noi-mcp-cli-api, build-app-van-hanh, kien-truc-he-thong-van-hanh
Nguồn: repo HKUDS/CLI-Anything tại commit 34f5195; ECC `docs/capability-surface-selection.md` và skill `mcp-server-patterns`; Cloudflare Blog "The next generation of MCP" ngày 06/08/2026; tài liệu Cloudflare Agents về remote MCP server; tài liệu Claude Code Guide For Startups

## Kết luận

Mỗi hệ thống Sao xây có **một lõi nghiệp vụ và bốn cổng**: API cho phần mềm khác, MCP server cho agent bên ngoài như Claude, CLI cho terminal và Claude Code, và MCP client để agent bên trong hệ thống điều khiển hệ thống khác. Cả bốn cổng gọi chung một bộ hành động đã khai báo, dùng chung xác thực, phân quyền, giới hạn tốc độ, ghi log về Hub. Không viết logic nghiệp vụ riêng cho từng cổng.

Với phần mềm bên ngoài không có API hay MCP, như phần mềm desktop, dùng phương pháp CLI-Anything: bọc phần mềm thật bằng một CLI có đầu ra JSON, chạy trên máy có cài phần mềm đó, rồi nối về hệ thống qua đường hầm hoặc hàng đợi.

## Chọn bề mặt nào cho năng lực nào

Hỏi theo thứ tự, dừng ở câu đầu tiên trả lời có:

1. Việc này phải xảy ra mọi lần, không cần phán đoán? Dùng **luật** trong CLAUDE.md hoặc hook.
2. Là quy trình, cẩm nang, chỉ nạp khi cần? Dùng **skill**.
3. Cần bộ công cụ có cấu trúc, gọi lặp lại từ nhiều client như Claude, Cursor, agent nội bộ? Dùng **MCP**.
4. Là thao tác đơn giản, chạy xong là thôi, không cần server sống? Dùng **CLI** hoặc script, bọc bằng skill nếu cần.
5. Chỉ là một bước gọi ra ngoài trong một luồng lớn? Gọi **API** thẳng trong code hoặc skill. Khi tích hợp đó thành trung tâm, gọi lặp lại từ nhiều nơi, mới nâng lên MCP.

Khi hai lựa chọn đều được, chọn bề mặt nhỏ hơn: ít tiến trình phải chạy, ít phụ thuộc, ít token.

## Kiến trúc một lõi, bốn cổng

```
                ┌──────────── Lõi nghiệp vụ: bộ hành động ────────────┐
                │ tên · mô tả · schema vào · schema ra · mức rủi ro    │
                │ đọc | ghi | xóa · cần duyệt? · idempotency key       │
                └──────────────────────────────────────────────────────┘
       ▲                  ▲                    ▲                    │
  REST API           MCP server              CLI               MCP client
  /api/v1/...        /mcp (stateless)     ops <lệnh> --json    gọi hệ thống khác
  phần mềm khác      Claude, agent ngoài  terminal, Claude Code agent trong hệ thống
       └──────── chung: xác thực · phân quyền · rate limit · audit log về Hub ────────┘
```

Mỗi hành động khai báo một lần trong `packages/core/actions/`, gồm:

| Trường | Ý nghĩa |
| --- | --- |
| `name` | Tên ổn định, dạng `deal.update_stage`. Đổi tên là đổi phiên bản |
| `description` | Viết cho agent đọc: làm gì, khi nào dùng, khi nào không |
| `input`, `output` | Schema zod. Sinh ra OpenAPI, inputSchema của MCP và trợ giúp của CLI từ cùng một nguồn |
| `risk` | `read`, `write` hoặc `destructive`. Quyết định có cần duyệt hay không |
| `scopes` | Quyền cần có, ví dụ `deals:write` |
| `idempotent` | Gọi hai lần có an toàn không; hành động ghi nhận `idempotency_key` |
| `rateLimit` | Giới hạn theo người dùng và theo token |

Từ bộ hành động này, ba cổng được sinh tự động: route REST, danh sách tool của MCP, và lệnh CLI. Cổng thứ tư, MCP client, là chiều ngược lại.

## Cổng 1: REST API

- Có phiên bản trong đường dẫn, xuất tài liệu OpenAPI tự động từ schema.
- Xác thực bằng token có phạm vi quyền, thu hồi được riêng từng token; token cho máy khác người dùng.
- Mọi hành động ghi nhận `Idempotency-Key`, trả lỗi có mã máy đọc được và câu người đọc được.
- Webhook ra ngoài ký bằng HMAC, có thử lại và hàng đợi lỗi.

## Cổng 2: MCP server trên Cloudflare

Đặc tả MCP mới nhất là bản 2026-07-28. Những điểm phải theo:

- **Không trạng thái.** Bỏ bắt tay khởi tạo và `Mcp-Session-Id`; mỗi request mang đủ phiên bản giao thức, danh tính và khả năng của client. Không cần định tuyến dính.
- **Header định tuyến.** Request Streamable HTTP mang `Mcp-Method` và `Mcp-Name` để WAF và gateway lọc mà không phải đọc thân JSON. Dùng điều này để giới hạn tốc độ theo từng tool.
- **Hỏi lại người dùng không cần luồng mở.** Server trả kết quả `input_required`, client gửi lại kèm câu trả lời. Dùng cơ chế này cho bước xác nhận trước hành động `destructive`.
- **Đã bỏ dần:** HTTP+SSE cũ, Sampling, Roots, Logging, đăng ký client động. Tính năng bị bỏ vẫn chạy ít nhất 12 tháng.
- **Xác thực OAuth 2.1:** ưu tiên client đăng ký trước; tiếp theo là Client ID Metadata Document; đăng ký động chỉ là đường lùi và sẽ bị gỡ sau hè 2027. Máy chủ ủy quyền trả tham số `iss`. Client gửi `resource` là địa chỉ chuẩn của server, token chỉ dùng được cho đúng server đó.

Cách dựng trên Cloudflare:

- Dùng `createMcpHandler` trong Worker không trạng thái. Hàm này nay có trong SDK MCP TypeScript chính thức và trong Agents SDK của Cloudflare.
- Không cần `McpAgent` cho MCP nữa. Chỉ dùng Durable Object khi nghiệp vụ cần trạng thái phối hợp, ví dụ khóa một bản ghi.
- Bọc bằng `@cloudflare/workers-oauth-provider` để có đủ endpoint ủy quyền, cấp token, kiểm Bearer trên `/mcp`; bật Client ID Metadata Document và khai báo resource metadata.
- Server cũ có phiên thì chạy song song một đường không trạng thái, xả hết phiên cũ rồi gỡ đường cũ.

Luật thiết kế tool cho agent:

- Tool đọc tách khỏi tool ghi. Tool `destructive` luôn đòi xác nhận.
- Mô tả tool viết cho agent: làm gì, đầu vào nào bắt buộc, trả về gì, lỗi hay gặp.
- Trả lỗi có cấu trúc để agent tự sửa, không trả stack trace.
- Có tool liệt kê, xem chi tiết, xem trạng thái để agent hiểu hiện trạng trước khi sửa.
- Kết quả danh sách có phân trang và gợi ý thời hạn cache bằng `ttlMs`.
- Mỗi lời gọi tool ghi một dòng vào `api_calls` gửi về Hub, kèm client nào, người nào, tool nào, kết quả.

## Cổng 3: CLI cho terminal và Claude Code

Mỗi hệ thống hoặc Hub có một CLI, ví dụ `ops` cho Hub và `<tên-app>` cho từng app. Luật lấy từ CLI-Anything:

- Mọi lệnh hỗ trợ `--json`. Mã thoát khác 0 khi lỗi, thông báo lỗi rõ để agent tự sửa.
- Có nhóm lệnh tự giới thiệu: `list`, `info`, `status`, `--help` đầy đủ.
- Lệnh ghi có `--dry-run`, chạy hai lần không hỏng dữ liệu.
- Đăng nhập bằng mã thiết bị hoặc token có phạm vi, lưu ở kho bí mật của hệ điều hành, không lưu file thường.
- CLI chỉ gọi REST API, không chạm thẳng database. Như vậy phân quyền và log đi chung một đường.
- Kèm một `SKILL.md` sinh tự động từ định nghĩa lệnh, để Claude Code biết CLI có lệnh gì và dùng ra sao.
- Phát hành qua gói npm riêng hoặc bản phát hành GitHub, ghim phiên bản.

## Cổng 4: MCP client cho agent trong hệ thống

Khi đặt agent Claude trong hệ thống của Sao để điều khiển hệ thống khác:

- Danh sách MCP server được phép gọi là danh sách trắng, khai báo theo từng khách hàng.
- Thông tin đăng nhập của từng khách lưu mã hóa, tách theo khách, không lộ ra prompt.
- Kết quả tool trả về là dữ liệu, không phải lệnh. Chống câu lệnh chèn trong nội dung bên ngoài.
- Có timeout, hạn mức, ngắt mạch theo tài liệu quản trị rủi ro. MCP ngoài hỏng thì nghiệp vụ vẫn chạy hoặc chuyển người.
- Hành động ghi ra hệ thống khác cần người duyệt cho tới khi tỷ lệ đúng đủ cao và Sao đồng ý nâng bậc.
- Có công tắc tắt khẩn cho từng kết nối.

## Điều khiển phần mềm chưa có API: phương pháp CLI-Anything

CLI-Anything là repo của HKUDS, khoảng 62.000 sao, giấy phép Apache 2.0. Repo đưa ra quy trình 7 pha để biến một phần mềm có giao diện thành CLI cho agent, và một kho hơn 80 CLI đã dựng sẵn cho GIMP, Blender, LibreOffice, Kdenlive, OBS, n8n, Zotero và nhiều phần mềm khác.

**Bảy pha:**

1. **Phân tích mã nguồn.** Tìm lõi xử lý tách khỏi giao diện; ánh xạ mỗi nút bấm thành một lời gọi hàm; hiểu định dạng tệp dự án; tìm CLI sẵn có của lõi như `ffmpeg`, `melt`; xem hệ thống undo vì mỗi lệnh undo là một thao tác CLI.
2. **Thiết kế CLI.** Vừa có chế độ lệnh đơn cho script, vừa có chế độ tương tác giữ trạng thái. Nhóm lệnh theo miền: dự án, thao tác chính, nhập xuất, cấu hình, phiên làm việc.
3. **Dựng.** Đi từ lớp dữ liệu, thêm lệnh xem trước rồi lệnh sửa, mỗi thao tác một lệnh; một module riêng gọi phần mềm thật; lưu phiên có khóa tệp để tránh ghi đè.
4. **Lập kế hoạch test.**
5. **Viết test**, gồm test đầu cuối gọi phần mềm thật với tệp thật.
6. **Ghi tài liệu test và sinh SKILL.md** từ định nghĩa lệnh.
7. **Đóng gói và cài đặt.**

**Luật không được bỏ:**

- Dùng phần mềm thật làm lõi, không viết lại tính năng bằng thư viện khác. Phần mềm chưa cài thì báo lỗi kèm cách cài.
- Khoảng trống khi xuất: hiệu ứng ghi vào tệp dự án sẽ mất nếu xuất bằng công cụ đơn giản. Thứ tự ưu tiên là bộ xuất gốc của phần mềm, rồi lớp dịch hiệu ứng sang công cụ xuất, cuối cùng mới là script để người chạy tay.
- Mọi hàm xuất phải được kiểm bằng phân tích tệp đầu ra. Chạy không lỗi chưa phải là đúng.
- Không chụp màn hình giao diện để làm bản xem trước; bản xem trước phải do phần mềm thật sinh ra.

**Đặt CLI-Anything vào hệ của Sao:**

- Worker trên Cloudflare không chạy được phần mềm desktop. CLI bọc phần mềm chạy trên máy của Sao, máy văn phòng hoặc một VPS có cài phần mềm đó.
- Nối về hệ thống bằng một trong hai đường: Cloudflare Tunnel tới một MCP server nhỏ chạy trên máy đó, hoặc máy đó kéo việc từ hàng đợi rồi đẩy kết quả lên R2. Đường hàng đợi an toàn hơn vì không mở cổng vào máy.
- Agent trên Claude Code dùng thẳng CLI trên máy. Agent trong hệ thống gọi qua MCP hoặc hàng đợi.

## Kết quả kiểm

| Repo | Kết luận | Ghi chú |
| --- | --- | --- |
| HKUDS/CLI-Anything @ 34f5195 | Vàng | Apache 2.0. Là kho tổng hợp nhiều CLI do cộng đồng đóng góp. Máy báo 17 phát hiện nghiêm trọng, đọc lại thì đều là hướng dẫn cài phần mềm gốc dạng tải về rồi chạy thẳng trong README, test và danh mục, ví dụ AdGuard Home, iTerm2, jimeng. Trình cài `cli-hub` có thể chạy các lệnh cài kiểu này. Có một tệp `.dll` trong CLI của một game. Cách dùng an toàn: chỉ cài plugin `cli-anything-plugin` để có quy trình 7 pha; mỗi CLI dựng sẵn kiểm riêng trước khi cài; không dùng `cli-hub` để tự cài các mục có lệnh tải về rồi chạy |
