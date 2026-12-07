# n8n làm bộ máy workflow chạy ngầm

Đọc file này khi thiết kế hoặc build automation bằng n8n. Trước khi làm thật, chạy giao thức trong `cap-nhat-tai-lieu.md`.

## Mục lục
1. n8n đứng ở đâu trong hub
2. Khái niệm cần nắm
3. Ba đường điều khiển n8n
4. Nối với instance của Sao
5. Hai node Zalo
6. Mẫu workflow chạy ngầm
7. Kỷ luật vận hành workflow
8. Khi nào không dùng n8n

## 1. n8n đứng ở đâu trong hub

n8n là lớp đầu nối và lớp nghiệp vụ dạng kéo thả: nhận webhook, chạy theo lịch, gọi API, rẽ nhánh, chờ, thử lại, gọi AI. Nó là bộ máy chạy ngầm, không phải nơi lưu dữ liệu gốc và không phải giao diện cho người dùng cuối.

Phân vai mặc định khi dùng cùng các công cụ khác trong skill:

| Việc | Đặt ở đâu |
|---|---|
| Nhận sự kiện từ Zalo, form, sàn, Haravan, rồi chuẩn hóa | n8n |
| Nhắc việc, leo thang, bản tin định kỳ, đối soát theo lịch | n8n |
| Quy trình nhiều bước có chờ người duyệt | n8n, dùng Wait hoặc webhook quay lại |
| Dữ liệu gốc | Database của hub hoặc Lark Base, không để trong n8n |
| Bảng nhỏ phục vụ workflow, ví dụ ánh xạ, cấu hình | n8n data table hoặc bảng trong hub |
| Giao diện | Chat, Lark, PWA |

## 2. Khái niệm cần nắm

- **Workflow** gồm một trigger và các node. Một workflow chỉ chạy tự động khi đã được bật. Từ dòng 2.x, n8n tách bản nháp và bản published: sửa xong phải publish thì bản chạy thật mới đổi.
- **Trigger** hay dùng: Webhook, Schedule, trigger của từng app, Error Trigger, Execute Workflow Trigger cho workflow con.
- **Webhook có hai URL**: URL test chỉ sống khi đang bấm nghe trong editor, URL production chỉ chạy khi workflow đã bật. Đăng ký URL production với bên thứ ba.
- **Credential** lưu riêng, mã hóa, không nằm trong JSON của workflow. Xuất workflow không kéo theo bí mật.
- **Execution** là một lần chạy. Xem lịch sử để gỡ lỗi. Đặt chính sách dọn lịch sử để database không phình.
- **Biểu thức** dạng `{{ $json.truong }}`. Node Code cho JavaScript khi biểu thức không đủ.
- **Workflow con** để tái dùng: ghi log sự kiện, gửi tin Zalo, kiểm quyền.
- **Community node** cài ở Settings > Community Nodes trên bản self-host. Node chưa được n8n xác minh không chạy trên n8n Cloud. Ở queue mode phải cài trên cả main và mọi worker.
- **Múi giờ**: đặt Asia/Ho_Chi_Minh ở instance và ở từng workflow có lịch, nếu không bản tin 8 giờ sáng sẽ chạy sai giờ.

## 3. Ba đường điều khiển n8n

| Đường | Dùng khi | Xác thực | Làm được gì |
|---|---|---|---|
| MCP server có sẵn của n8n | Claude trên chat, Cowork, Desktop cần đọc, chạy, tạo, sửa workflow | OAuth, hoặc access token | Tìm workflow, xem chi tiết, chạy, test với pin data, publish, xem lịch sử phiên bản, xem execution, tra node, tạo và sửa workflow, data table |
| n8n CLI, gói `@n8n/cli` | Có shell chạm được tới instance, ví dụ Claude Code hoặc shell trên máy Sao | URL và API key | workflow, execution, credential, project, tag, variable, data-table, package, source-control, audit |
| Public API | Gọi từ code hoặc từ chính một workflow | Header `X-N8N-API-KEY` | Tương tự CLI, ở dạng REST tại `/api/v1` |

**MCP server**
- Bật ở Settings > Instance-level MCP > Enable MCP access. Cần quyền owner hoặc admin của instance.
- Server URL có dạng `https://<tên miền n8n>/mcp-server/http`. Lấy URL chính xác trong hộp Connect a client, không lấy từ thanh địa chỉ.
- Từng workflow phải được đánh dấu Available in MCP thì Claude mới thấy. Mọi client đã nối đều thấy toàn bộ workflow đã đánh dấu.
- `execute_workflow` mặc định chạy bản published. Muốn chạy bản nháp phải chỉ định chế độ manual.
- Tạo và sửa workflow qua MCP cần n8n từ 2.13. Quyền theo project và folder cần 2.24.
- Nếu n8n đứng sau reverse proxy, proxy phải cho qua các header `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`.
- Nối vào Claude: trong phần Connectors của Claude, thêm custom connector với Server URL ở trên rồi duyệt OAuth. Trên Claude Code: `claude mcp add --transport http n8n https://<tên miền>/mcp-server/http`.

**n8n CLI**
- Chạy không cần cài: `npx @n8n/cli workflow list`. Cài hẳn: `npm install -g @n8n/cli`.
- Cấu hình: `n8n-cli config set-url <url>` và `n8n-cli config set-api-key <key>`, hoặc biến môi trường `N8N_URL`, `N8N_API_KEY`.
- Lệnh hay dùng: `n8n-cli workflow list`, `n8n-cli workflow get <id> --format json`, `cat wf.json | n8n-cli workflow create --stdin`, `n8n-cli workflow activate <id>`, `n8n-cli execution list --status=error --limit=10`, `n8n-cli credential schema <type>`.
- `n8n-cli skill install --global` cài sẵn skill cho Claude Code.
- CLI này khác lệnh `n8n` phía server. Lệnh phía server chạy ngay trên máy chủ, chạm thẳng database, dùng cho sao lưu, export, import hàng loạt, reset khẩn cấp.

**Public API**
- Tạo key ở Settings > n8n API. Key không thuộc gói Enterprise có toàn quyền trên tài nguyên của tài khoản, nên coi nó như mật khẩu.
- Ví dụ: `curl 'https://<tên miền>/api/v1/workflows?active=true' -H 'X-N8N-API-KEY: <key>'`.

Chọn đường: ưu tiên MCP khi làm việc trong chat hoặc Cowork. Dùng CLI khi có shell và cần thao tác hàng loạt hoặc đưa workflow vào git. Dùng API khi một hệ thống khác cần điều khiển n8n.

Không bao giờ dán API key hay token vào chat, file tài liệu, hay repo. Sao tự nhập key vào chỗ cấu hình.

**Bộ skill và plugin giúp Claude dựng workflow đúng ngay lần đầu**

Có MCP rồi Claude vẫn dễ dựng sai biểu thức, sai cấu hình node. Hai bộ skill sau bù phần đó. Cả hai phải qua skill `kiem-tra-repo` trước khi cài, và chỉ cài một bộ để không trùng công cụ.

| | n8n-io/skills | czlonkowski/n8n-skills kèm czlonkowski/n8n-mcp |
|---|---|---|
| Ai làm | Đội n8n, bản chính thức | Cộng đồng, giấy phép MIT |
| Đi với | MCP server có sẵn của n8n, xác thực OAuth | MCP server riêng n8n-mcp, dùng API key của n8n |
| Yêu cầu | n8n từ 2.2.0 đã bật Instance-level MCP | n8n API key. Bản n8n-mcp có dạng hosted của bên thứ ba và dạng tự chạy |
| Có gì | 14 skill, hơn 50 tài liệu tham chiếu, hook nạp hướng dẫn đầu phiên và trước các lệnh quan trọng | 14 skill, MCP có tài liệu của hơn ba nghìn node và kho template, công cụ kiểm tra workflow |
| Cài trên Claude Code | `/plugin marketplace add n8n-io/skills` rồi `/plugin install n8n-skills@n8n-io`, nhập URL gốc của instance, sau đó vào `/mcp` để xác thực | `/plugin install czlonkowski/n8n-skills`, và cấu hình n8n-mcp riêng |
| Lưu ý | Có hook tự chạy | Có hook tự chạy. Tệp cấu hình mặc định trỏ tới MCP hosted `api.n8n-mcp.com`. Không đưa API key của instance thật qua bản hosted, dùng bản tự chạy bằng npx hoặc Docker |

Mặc định dùng bộ chính thức `n8n-io/skills`, vì nó đi thẳng với MCP của chính n8n, xác thực OAuth, không có máy chủ trung gian của bên thứ ba. Dùng thêm n8n-mcp của cộng đồng khi cần tra tài liệu node và template sâu hơn, ở dạng tự chạy.

Chính tác giả n8n-mcp cảnh báo không để AI sửa trực tiếp workflow đang chạy thật: nhân bản workflow trước khi sửa, test ở môi trường thử, xuất bản sao lưu. Điều này khớp với luật an toàn ở mục 4.

Sao có gửi một video giới thiệu một repo tự động hóa n8n. Nội dung video chưa đọc được, nên hai bộ trên là ứng viên, chưa chắc là repo trong video. Khi Sao cho biết tên repo, kiểm repo đó và cập nhật mục này.

Các bộ skill này cần Claude Code. Chưa cài được từ chat thường.

## 4. Nối với instance của Sao

Instance: `https://n8n.vodaitinh.com`. Server URL MCP dự kiến: `https://n8n.vodaitinh.com/mcp-server/http`, cần xác nhận lại trong hộp Connect a client.

Quy trình mỗi phiên cần đụng n8n:

1. Kiểm trong danh sách công cụ xem đã có công cụ n8n chưa. Có thì gọi lấy bối cảnh instance trước để biết phiên bản và các workflow đang có.
2. Chưa có: nói rõ với Sao là chưa nối, và đưa đúng các bước ở mục 3 cho đường MCP. Không giả vờ đã thao tác được.
3. Khi chat được nối với máy của Sao và Sao yêu cầu, có thể mở trình duyệt để vào n8n. Việc bật MCP ở cấp instance và việc thêm connector vào Claude là thay đổi quyền, làm khi Sao xác nhận và để Sao tự bấm bước duyệt OAuth.
4. Instance này do bên kỹ thuật của Sao quản. Trước khi bật MCP hoặc cài community node, xác nhận Sao có quyền owner hoặc admin, nếu không thì nhờ người quản trị làm.

Luật an toàn khi điều khiển instance thật:
- Mặc định chỉ đọc. Tạo mới thì tự do ở dạng nháp và chưa bật.
- Sửa, publish, bật, tắt, xóa workflow đang chạy thật: nêu rõ sẽ đổi gì và chờ Sao đồng ý.
- Trước khi sửa một workflow đang chạy, lấy bản JSON hiện tại làm bản lùi.
- Không đọc hay xuất nội dung credential.
- Chạy thử bằng pin data hoặc dữ liệu giả, không gửi tin thật cho khách khi test.

## 5. Hai node Zalo

| | n8n-nodes-zalo-platform | n8n-nodes-zalo-user-by-noti |
|---|---|---|
| Nền | Zalo Bot Platform, API chính thức | Tài khoản Zalo cá nhân qua thư viện zca-js, API không chính thức |
| Trạng thái | Đã được n8n xác minh, chạy cả trên n8n Cloud | Chỉ chạy trên self-host |
| Rủi ro | Thấp | Vi phạm điều khoản Zalo, tài khoản có thể bị khóa vĩnh viễn |
| Xác thực | Bot Token dạng `bot_id:secret_key`, lấy từ OA Zalo Bot Manager | Quét QR bằng node Zalo Đăng Nhập QR, node tự tạo credential qua n8n API |
| Node | Zalo Bot Trigger, Zalo Bot | Zalo Đăng Nhập QR, Zalo User, Zalo User Trigger |
| Làm được | Nhận tin qua webhook, gửi tin, ảnh, sticker, chat action, quản webhook, getUpdates | 144 thao tác: tin nhắn, hội thoại, bạn bè, người dùng, nhóm, bảng nhóm, tài khoản, sticker, kinh doanh, nhãn, tiện ích. Trigger realtime qua websocket |

**n8n-nodes-zalo-platform, dùng làm mặc định**
- Trigger tự đăng ký và gỡ webhook khi bật tắt workflow, tự kiểm header `X-Bot-Api-Secret-Token`.
- Đầu ra bắt đầu từ `event_name`. Biểu thức hay dùng: `{{ $json.message.chat.id }}`, `{{ $json.message.from.id }}`, `{{ $json.message.text }}`, `{{ $json.message.chat.chat_type }}`.
- Trả lời luôn dùng `chat.id`. Trong chat riêng `chat.id` bằng `from.id`, trong nhóm thì khác nhau. Trả lời vào `from.id` trong nhóm sẽ thành nhắn riêng. ID nhóm đã thấy bắt đầu bằng `zgr-`.
- Trong nhóm, Zalo chỉ gửi về webhook khi bot được nhắc tên hoặc khi có người trả lời tin của bot. Chat nhóm của bot đang ở giai đoạn thử nghiệm nội bộ phía Zalo, chưa chắc bot nào cũng mời vào nhóm được. Thêm bot vào nhóm bằng link mời trong mini app Zalo Bot Creator, do quản trị nhóm bấm.
- Tin tối đa 2000 ký tự. Ảnh gửi bằng URL HTTPS.
- `getUpdates` và webhook loại trừ nhau.
- Tên bot phải bắt đầu bằng chữ Bot.
- Nếu n8n đứng sau Cloudflare: Zalo gửi webhook với `User-Agent: Java/1.8.0_192` và Cloudflare chặn mặc định. Phải tạo rule cho qua với đường dẫn chứa `/webhook`. Xem README của node để lấy đủ các rule.
- Hệ quả thiết kế: bot không đọc được mọi tin trong nhóm, nên ý tưởng chat là nơi lưu log phải dựa trên lệnh, nhắc tên bot và nút, không dựa trên việc bot nghe lén toàn bộ hội thoại.

**n8n-nodes-zalo-user-by-noti, dùng có điều kiện**
- Đây là công cụ duy nhất trong bộ làm được việc trên tài khoản cá nhân: đọc mọi tin trong nhóm, gửi tin dưới tên người thật, quản bạn bè, nhãn. Đổi lại là rủi ro mất tài khoản.
- Chỉ đề xuất khi cả ba điều kiện đúng: Sao hoặc khách đã được nói rõ rủi ro và chấp nhận, dùng tài khoản phụ chứ không phải tài khoản chính của chủ hay của sale chủ lực, và luồng này không phải xương sống của hệ thống. Luôn có đường lùi sang Zalo Bot hoặc Zalo OA.
- Giữ tần suất gửi thấp, có độ trễ ngẫu nhiên giữa các tin. Không dùng để gửi hàng loạt cho người lạ.
- Mỗi tài khoản chỉ có một listener. Mở Zalo Web trên trình duyệt làm trigger rớt kết nối.
- Cookie gắn với phiên. Đăng nhập nơi khác làm cookie hết hạn. Tránh khởi động lại n8n liên tục kèm đăng nhập mới.
- Cần credential n8n API để node tự tạo credential Zalo sau khi quét QR.
- Dữ liệu hội thoại của người khác trong nhóm là dữ liệu cá nhân. Ghi log phải có thông báo cho thành viên nhóm.
- Trong Blueprint gửi khách, ghi rõ luồng nào chạy trên kênh không chính thức và rủi ro đi kèm.

Các kênh Zalo chính thức khác không nằm trong hai node này: Zalo OA và ZBS cho tin chăm sóc khách hàng. Gọi qua node HTTP Request hoặc qua CNV, và dùng skill `zalo-zbs-template` khi soạn mẫu tin.

## 6. Mẫu workflow chạy ngầm

**Nhận sự kiện và ghi log.** Webhook hoặc Zalo Bot Trigger → chuẩn hóa về mẫu sự kiện của hub → kiểm trùng bằng mã sự kiện → ghi tầng thô → gọi workflow con xử lý nghiệp vụ → trả lời nhanh cho nguồn. Trả 200 cho bên gửi trước, xử lý nặng sau.

**Lệnh trong chat.** Zalo Bot Trigger → tách lệnh và tham số → kiểm người gửi có quyền không theo bảng ánh xạ người dùng → Switch theo lệnh → đọc hoặc ghi hub → trả lời vào `chat.id`.

**Thẻ duyệt.** Sự kiện cần duyệt → soạn tin có đủ ngữ cảnh và cách trả lời → gửi người duyệt → Wait chờ webhook quay lại hoặc chờ tin trả lời khớp mã yêu cầu → ghi quyết định → thực thi. Có nhánh quá hạn để nhắc và leo thang.

**Đồng hồ nhắc việc.** Schedule mỗi 15 phút → truy vấn bản ghi quá ngưỡng ở từng trạng thái → loại các bản ghi đã nhắc trong khoảng lặng → gửi nhắc → ghi sự kiện đã nhắc. Chỉ chạy trong khung giờ làm việc.

**Bản tin theo vai.** Schedule theo giờ của từng vai → truy vấn tầng phục vụ → dựng tin ngắn có so sánh → gửi → ghi sự kiện đã gửi.

**Đối soát.** Schedule hằng đêm → kéo số từ nguồn và từ hub → so → lệch thì báo người trông coi kèm danh sách bản ghi lệch.

**Xử lý lỗi chung.** Một workflow Error Trigger dùng chung: ghi lỗi vào hub, báo người trông coi qua kênh khác với kênh vừa lỗi. Mọi workflow thật đều trỏ Error Workflow về đây.

## 7. Kỷ luật vận hành workflow

- Đặt tên theo mẫu `[Mảng] Động từ đối tượng`, ví dụ `[CRM] Nhắc lead quá hạn`. Gắn tag theo dự án và theo môi trường.
- Mỗi workflow làm một việc. Phần dùng lại tách thành workflow con.
- Chịu được chạy trùng: cùng một sự kiện tới hai lần không tạo hai bản ghi và không gửi hai tin.
- Node gọi ra ngoài bật Retry On Fail có giới hạn. Gửi hàng loạt thì chia lô và có Wait giữa các lô để không vượt hạn mức.
- Ghi chú bằng sticky note ngay trên canvas: workflow này làm gì, ai sở hữu, phụ thuộc gì.
- Xuất JSON workflow vào repo dự án sau mỗi lần đổi, kèm dòng thay đổi. Đây là bản sao lưu và là lịch sử.
- Tách dữ liệu test và dữ liệu thật bằng biến hoặc bằng workflow riêng. Không test trên nhóm chat của khách.
- Có công tắc dừng khẩn cấp: biết cách tắt nhanh mọi workflow gửi tin ra ngoài.
- Theo dõi tỷ lệ execution lỗi hằng tuần. Workflow lỗi âm thầm là rủi ro lớn nhất của automation chạy ngầm.
- Sao lưu database và khóa mã hóa của n8n. Mất khóa mã hóa là mất toàn bộ credential.

## 8. Khi nào không dùng n8n

- Logic cần độ trễ rất thấp hoặc lưu lượng rất lớn: viết code trên Workers.
- Logic nghiệp vụ lõi phức tạp, cần kiểm thử tự động chặt chẽ: viết code, dùng n8n ở rìa để nối.
- Automation đơn giản nằm trọn trong Lark Base: dùng Automations hoặc Workflow của Base.
- Doanh nghiệp không có ai trông instance: cân nhắc n8n Cloud hoặc giảm số workflow xuống mức trông được.
