# Kho repo đã kiểm cho việc build app

Đọc file này khi cần một năng lực mà repo ngoài đã làm sẵn, hoặc khi setup Claude Code cho một dự án. Mọi repo dưới đây đã được clone và quét tĩnh ngày 15/11/2026 bằng skill `kiem-tra-repo`, không chạy lệnh cài nào. Kết quả chỉ đúng cho commit đã ghi. Trước khi cài thật, kiểm lại ở commit hiện hành.

## Mục lục
1. Bảng tổng hợp
2. Dùng repo nào cho việc gì
3. Ghi chú từng repo
4. Luật dùng kho này
5. Cách bổ sung repo mới

## 1. Bảng tổng hợp

| Repo | Là gì | Giấy phép | Commit | Kết luận | Cài trên Claude Code |
|---|---|---|---|---|---|
| GoogleChrome/modern-web-guidance-src | Nguồn của bộ skill Modern Web Guidance: hướng dẫn dùng API web hiện đại thay cho mẫu cũ | Apache 2.0 | 5e5cd33 | Xanh | `npx modern-web-guidance@latest install` |
| Appllama/appllama-skills | Hai skill dựng app di động theo chuẩn các app doanh thu cao | MIT | dd5caae | Vàng | `npx skills@latest add appllama/appllama-skills` |
| microsoft/VibeVoice | Bộ mô hình giọng nói mã nguồn mở: nhận dạng và tổng hợp | MIT | 16fb2cb | Vàng | Không phải plugin. Chạy trên máy có GPU |
| patchy631/ai-engineering-hub | Hơn 93 dự án mẫu về LLM, RAG, agent | MIT | 042aeb5 | Vàng | Không cài. Clone để học từng dự án con |
| cloudflare/skills | Bộ skill chính thức của Cloudflare: Workers, Durable Objects, Wrangler, Agents SDK, hiệu năng web | Apache 2.0 | cbf893b | Xanh | `/plugin marketplace add cloudflare/skills` rồi `/plugin install cloudflare@cloudflare` |
| n8n-io/skills | Bộ skill chính thức của n8n, 15 skill, đi với MCP của n8n | Apache 2.0 | 626f50f | Vàng | `/plugin marketplace add n8n-io/skills` rồi `/plugin install n8n-skills@n8n-io` |
| obra/superpowers | Bộ skill quy trình phát triển: brainstorm, lập kế hoạch, TDD, gỡ lỗi có hệ thống, kiểm trước khi báo xong | MIT | 22f0b46 | Vàng | `/plugin install superpowers@claude-plugins-official` |
| vercel-labs/agent-skills | Skill về React, hướng dẫn thiết kế web, React Native | Chưa thấy tệp giấy phép ở gốc repo | 1a2c79d | Vàng | `npx skills add vercel-labs/agent-skills` |
| anthropics/skills | Bộ skill mẫu của Anthropic: frontend-design, webapp-testing, mcp-builder, claude-api, skill-creator | Chưa thấy tệp giấy phép ở gốc repo, từng skill có điều khoản riêng | 1780c5e | Xanh | Phần lớn đã có sẵn trong Claude của Sao |
| mattpocock/skills | Bộ skill kỹ thuật phần mềm | MIT | 4ae2317, quét ngày 10/11 | Xanh | `claude plugin install mattpocock-skills@claude-plugins-official` |

Vàng nghĩa là dùng được nhưng có điểm phải biết trước, ghi ở mục 3. Không có repo nào ra Đỏ sau khi đọc lại bằng mắt. Máy quét báo Đỏ cho ba repo vì gặp lệnh cài kiểu tải về rồi chạy thẳng trong tài liệu hướng dẫn và mã chấm điểm, không phải mã tự chạy.

Mình không tra được số sao và ngày tạo của các repo ở mục tự tìm vì phiên làm việc không gọi được GitHub API. Uy tín nguồn dựa trên chủ repo là tổ chức chính thức hoặc tác giả đã biết.

## 2. Dùng repo nào cho việc gì

| Việc trong dự án | Dùng |
|---|---|
| Viết HTML, CSS, JavaScript phía trình duyệt, PWA | Modern Web Guidance. Trong Claude của Sao đã có sẵn skill `modern-web-guidance`, nạp nó trước khi viết giao diện |
| Viết Workers, D1, Durable Objects, Queues, triển khai | cloudflare/skills |
| Dựng và sửa workflow n8n | n8n-io/skills cùng MCP của n8n |
| Quy trình build có kỷ luật: kế hoạch, TDD, gỡ lỗi | mattpocock/skills là mặc định. obra/superpowers là lựa chọn thay thế, chỉ cài một trong hai để không trùng vai |
| Thiết kế màn hình app di động, luồng onboarding, điều hướng, chuyển động | Nguyên tắc của Appllama, đã rút vào `chuan-app-dinh.md` |
| Viết component React đúng cách | vercel-labs/agent-skills, skill react-best-practices và composition-patterns |
| Kiểm thử web app trên trình duyệt | webapp-testing trong anthropics/skills |
| Gọi Claude API, dựng agent | claude-api trong anthropics/skills, cùng `he-agent.md` |
| Chép lời ghi âm tiếng Việt, tự chạy trên máy có GPU | VibeVoice-ASR, xem `voice.md` |
| Học một mẫu thiết kế AI chưa từng làm | ai-engineering-hub, xem `hoc-tu-du-an-mau.md` |

## 3. Ghi chú từng repo

**Modern Web Guidance.** Do các đội Chrome, Edge, Firefox và MDN cùng trông coi. Kho nguồn có khoảng 250 bài hướng dẫn chia theo nhóm: hành vi giao diện 45, hiệu năng 29, thành phần giao diện 28, biểu mẫu 27, thiết kế hình ảnh 27, CSS 20, bảo mật 17, PWA 10, HTML 11, và các nhóm nhỏ hơn. Dùng thử không cần cài: `npx modern-web-guidance@latest search "<việc cần làm>"`, `retrieve "<mã bài>"`, và `legacy-scan .` để quét mã cũ cần hiện đại hóa. Repo có đuôi src là kho nguồn và công cụ chấm điểm, bản để cài là `GoogleChrome/modern-web-guidance`.

**Appllama.** Hai skill đi theo cặp: một skill nghiên cứu màn hình thật của các app doanh thu cao qua MCP của Appllama, một skill đặt chuẩn dựng màn hình. Ba điểm phải biết. MCP là dịch vụ hosted của bên thứ ba tại `mcp.appllama.io`, tính theo credit, gói Pro ghi 1.500 credit mỗi tháng, nên cần tài khoản và có thể tốn tiền. Skill thiết kế viết cho Expo và React Native, trong khi stack mặc định của Sao là PWA, nên dùng phần nguyên tắc chứ không dùng phần mã. Skill thiết kế chạy độc lập được, cài riêng bằng `--skill appllama-app-design-skill`.

**VibeVoice.** Của Microsoft, tự ghi là dự án nghiên cứu và không khuyến nghị dùng thương mại khi chưa kiểm thử thêm. Chi tiết và cách dùng ở `voice.md`. Lệnh Docker trong tài liệu dùng quyền mở rộng `--privileged` và `--net=host`, chỉ chạy trên máy tách biệt.

**ai-engineering-hub.** Máy quét báo 40 chỗ tải về rồi chạy thẳng: đó là lệnh cài Ollama và uv trong README của các dự án con. Không chạy các lệnh đó theo kiểu dán nguyên, cài công cụ theo đường chính thức. Mỗi dự án con có thư viện phụ thuộc và khóa API riêng, kiểm riêng từng dự án trước khi chạy.

**cloudflare/skills.** 22 skill, không có hook. Skill workers-best-practices mở đầu bằng đúng tinh thần của bộ skill này: kiến thức về Workers có thể đã cũ, ưu tiên tra tài liệu. Plugin kèm MCP của Cloudflare, khi cài sẽ cần đăng nhập tài khoản Cloudflare.

**n8n-io/skills.** Có hook chạy đầu phiên và trước các lệnh quan trọng của MCP n8n. Đã đọc: hook nạp hướng dẫn vào ngữ cảnh, và mỗi ngày một lần kiểm phiên bản plugin và phiên bản n8n, có ghi tệp đệm vào thư mục `.cache` trong thư mục cá nhân. Đây là bộ đã đặt làm mặc định trong `n8n.md` của skill kiến trúc.

**obra/superpowers.** Có hook đầu phiên, đã đọc: chỉ đọc một tệp skill của chính nó và đưa vào ngữ cảnh. Skill gỡ lỗi có ví dụ lệnh xem trạng thái keychain của macOS, là ví dụ chẩn đoán chứ không tự chạy. Hook đầu phiên làm mọi phiên nặng thêm một đoạn hướng dẫn.

**vercel-labs/agent-skills.** Có skill triển khai lên Vercel, không dùng cho stack Cloudflare. Chỉ lấy phần React và hướng dẫn thiết kế web. Chưa thấy tệp giấy phép ở gốc repo, nên chỉ cài để dùng, không chép nội dung vào thứ sẽ phân phối.

## 4. Luật dùng kho này

- Cài theo dự án, không cài hết. Mỗi plugin làm nặng ngữ cảnh mỗi phiên, và hai bộ cùng vai sẽ giẫm nhau.
- Bảng này cũ dần. Plugin tự cập nhật nghĩa là mã đang chạy không còn là mã đã kiểm. Kiểm lại khi có bản lớn.
- Repo nào có MCP hosted của bên thứ ba thì không đưa khóa và dữ liệu thật qua đó khi chưa cân nhắc.
- Nội dung rút từ repo vào các file của skill này là nguyên tắc viết lại bằng lời của mình, có ghi nguồn. Không chép nguyên văn.
- Các bộ skill này chạy trên Claude Code. Trong chat thường, dùng phần đã rút vào các file tham chiếu của skill này.
- Quét tĩnh không thay được phần mềm diệt virus và không bảo đảm tuyệt đối.

## 5. Cách bổ sung repo mới

Khi Sao gửi một repo, hoặc khi cần tìm repo cho một năng lực mới:

1. Chạy `kiem-tra-repo` đủ 6 bước.
2. Đọc để trả lời ba câu: nó giải việc gì trong quy trình build, có khớp stack không, có trùng vai với thứ đã có không.
3. Rút nguyên tắc vào file tham chiếu phù hợp, ghi nguồn.
4. Thêm một dòng vào bảng ở mục 1 và mục 2.
5. Báo Sao kết luận, điểm phải biết, và lệnh cài.

Các hướng đáng tìm thêm khi dự án cần: skill chính thức của Lark trong `larksuite/cli`, bộ khung PWA, thư viện hàng đợi và đồng bộ offline, công cụ đánh giá chất lượng agent.
