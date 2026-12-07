# API AI miễn phí: đánh giá và kiến trúc tích hợp vào hệ vận hành

Cập nhật: 21/11/2026 · Nguồn gốc: Docs https://claude.ai/artifact/WiBMWqzJ5g2hbYAfiwJdCp
Dùng cho skill: kien-truc-he-thong-van-hanh, build-app-van-hanh

## Kết luận nhanh

API miễn phí dùng tốt cho các việc AI nội bộ, khối lượng thấp, trên dữ liệu không có thông tin cá nhân và lỡ hỏng thì làm lại được. Không dựng luồng phục vụ khách hàng hay xử lý dữ liệu khách trên free tier. Ba bên đáng dùng trong vận hành thật là **Cloudflare Workers AI**, **Groq** và **Google Gemini**; OpenRouter và Mistral chỉ làm đường dự phòng hoặc để thử model.

Khung quyết định cho mỗi việc AI, hỏi theo thứ tự:

1. **Dữ liệu có thông tin cá nhân hay bí mật kinh doanh không?** Có thì chỉ đi Cloudflare Workers AI (cam kết không train, không giữ dữ liệu) hoặc API trả phí. Gemini free và Mistral free có thể lấy dữ liệu để train.
2. **Việc này có phục vụ khách hàng hoặc chạy production thương mại không?** Có thì cần API trả phí có SLA. Cohere trial và NVIDIA cấm dùng production.
3. **Sai thì có sửa được trong vài phút không?** Không thì AI chỉ soạn, người duyệt, bất kể model miễn phí hay trả phí.
4. **Khối lượng mỗi ngày có nằm trong hạn mức không?** Quy đổi ra số lượt việc ở mục Năng lực thật mỗi ngày. Vượt thì xếp hàng chạy theo lô hoặc tràn sang đường trả phí có trần chi phí.

Kiến trúc đúng là một **AI Gateway** riêng chạy trên Cloudflare Workers: mọi n8n, Lark, app đều gọi vào một cổng, cổng tự che dữ liệu cá nhân, chọn model theo loại việc, tự chuyển nhà cung cấp khi hết hạn mức, kiểm đầu ra theo schema và ghi log từng lần gọi. Nhờ vậy đổi model chỉ là đổi cấu hình, không sửa workflow.

Lưu ý về kiểm thử: các con số đã đối chiếu với tài liệu chính thức của nhà cung cấp, nhưng chưa gọi thử API thật. Mục Lộ trình có bộ kiểm thử để chạy khi đã có key.

## Đối chiếu 2 danh sách

Bài dev.to viết tháng 6/2026 đã lỗi thời 4 trên 11 mục; bài Apidog chốt ngày 22/10/2026 khớp với tài liệu chính thức hơn. Free tier đổi theo quý, nên mọi hệ thống dùng chúng phải đổi được nhà cung cấp mà không sửa code.

| Nhà cung cấp | dev.to nói (06/2026) | Thực tế đã kiểm (11/2026) |
| --- | --- | --- |
| GitHub Models | Free, catalog xoay vòng | Đã ngừng hẳn từ 30/7/2026, API không còn ([GitHub](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)) |
| Cerebras | ~1 triệu token mỗi ngày, không cần thẻ | Free tier mở đã dừng 21/7/2026; tài khoản mới chỉ nhận $5 sau khi gắn thẻ, hết hạn sau 30 ngày |
| Hugging Face | Serverless Inference miễn phí | Không còn credit hằng tháng cho tài khoản free; PRO được $2 mỗi tháng |
| Groq | `llama-3.3-70b-versatile` | Model free hiện tại là `openai/gpt-oss-120b`, `openai/gpt-oss-20b`, `qwen/qwen3.8-27b`, kèm Whisper ([Groq](https://console.groq.com/docs/rate-limits)) |
| NVIDIA | Credit miễn phí | Hệ credit đã bỏ; chỉ cho prototype, production cần giấy phép NVIDIA AI Enterprise |
| Gemini, OpenRouter, Cloudflare, Mistral, Cohere, SambaNova | Còn free | Vẫn còn, số liệu chi tiết ở mục dưới |

Bài học kiến trúc: không bao giờ gắn cứng tên nhà cung cấp hay tên model trong workflow. Giữ chúng trong một bảng cấu hình của AI Gateway, và kiểm lại hạn mức mỗi tháng.

## Đánh giá từng nhà cung cấp

Cloudflare Workers AI xếp đầu cho hệ vận hành vì là bên duy nhất vừa free mỗi ngày vừa cam kết không dùng dữ liệu để train, lại nằm sẵn trong stack Cloudflare. Hạng A là dùng được cho vận hành nội bộ; B là đường dự phòng; C là chỉ để thử; D là bỏ.

| Nhà cung cấp | Hạn mức free | Dữ liệu gửi lên | Dùng thương mại | Hạng và vai trò |
| --- | --- | --- | --- | --- |
| [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/platform/pricing/) | 10.000 Neurons mỗi ngày, reset 00:00 UTC (7 giờ sáng giờ Việt Nam); text 300 RPM; vượt thì $0,011 mỗi 1.000 Neurons | [Không train, không giữ nội dung](https://developers.cloudflare.com/workers-ai/platform/data-usage/) | Được, là dịch vụ chính thức của Cloudflare | **A.** Làn mặc định cho việc có dữ liệu nội bộ, phân loại, tách thông tin, embedding |
| [Groq](https://console.groq.com/docs/rate-limits) | gpt-oss-120b, gpt-oss-20b, qwen3.8-27b: 30 RPM, 1.000 RPD, 8K TPM, 200K TPD; Whisper 2.000 RPD, 28.800 giây audio mỗi ngày | [Mặc định không giữ; log tối đa 30 ngày khi cần xử lý sự cố; bật được Zero Data Retention](https://console.groq.com/docs/your-data) | Tài liệu không cấm | **A.** Chép lời voice note, gọi ngắn cần nhanh. Trần 8K token mỗi phút là giới hạn chạm trước |
| [Google Gemini](https://ai.google.dev/gemini-api/docs/pricing) | Flash, Flash-Lite, 2.5 Pro, Gemma 4, embedding miễn phí; số cụ thể chỉ hiện trong AI Studio, tính theo project | [Có thể dùng để cải thiện sản phẩm, người của Google có thể đọc; cấm gửi dữ liệu nhạy cảm](https://ai.google.dev/gemini-api/terms) | Dành cho mục đích kinh doanh, người dùng từ 18 tuổi | **A cho dữ liệu công khai.** Context dài, đọc ảnh, viết nội dung sản phẩm, tóm tắt số liệu đã gộp |
| [OpenRouter](https://openrouter.ai/docs/api-reference/limits) | Model `:free`: 20 RPM, 50 RPD; 1.000 RPD sau khi từng mua đủ 10 credit | Tuỳ bên chạy model, phải xem từng model | Không nêu | **B.** Một key thử nhiều model; danh sách free đổi hằng tháng |
| [Mistral](https://help.mistral.ai/en/articles/450104-how-can-i-try-the-api-for-free-with-the-experiment-plan) | Free mode, hạn mức xem trong Admin Panel; cần xác minh số điện thoại | Có thể dùng để train | Chỉ để thử và prototype | **B.** Dự phòng cho việc trên dữ liệu công khai |
| SambaNova | 20 RPM, 20 RPD, 200K token mỗi ngày mỗi model | Không nêu | Không nêu | **C.** 20 lượt mỗi ngày chỉ đủ chạy thử |
| Cohere trial | 1.000 lượt mỗi tháng; chat 20 RPM, rerank 10 RPM | Không nêu | Cấm dùng production và thương mại | **C.** Thử rerank cho kho kiến thức |
| NVIDIA API catalog | Không công bố RPM | Không nêu | Chỉ prototype | **C.** Thử model mới |
| GitHub Models, Cerebras free, Hugging Face free | Đã hết | | | **D.** Bỏ khỏi mọi danh sách dự phòng |

Về chất lượng: các model free đều giỏi phân loại, tách thông tin, tóm tắt và viết lại nội dung ngắn. Chúng kém Claude rõ ở suy luận nhiều bước, soạn văn bản dài đúng giọng thương hiệu, và tiếng Việt có dấu ở model nhỏ như Llama 3.1 8B. Luôn đo trên bộ ví dụ tiếng Việt thật trước khi chọn.

## Năng lực thật mỗi ngày

Gộp cả ba làn A, hệ thống được khoảng 1.400 lượt phân loại tin nhắn, 8 giờ chép lời audio và hơn 9 triệu token embedding mỗi ngày mà không tốn đồng nào. Đủ cho một đội 10 tới 30 người, chưa đủ cho chatbot mở cho khách.

Giả định một lượt việc điển hình: 800 token vào gồm prompt và tin nhắn, 150 token ra dạng JSON. Số Neurons lấy từ bảng giá Cloudflare, phép tính đã chạy bằng code.

| Làn và model | Chi phí mỗi lượt | Lượt mỗi ngày | Giới hạn chạm trước |
| --- | --- | --- | --- |
| Workers AI, Qwen3 30B A3B | 8,3 Neurons | ~1.200 | Neurons ngày |
| Workers AI, GPT-OSS 20B | 18,6 Neurons | ~530 | Neurons ngày |
| Workers AI, Llama 3.1 8B | 31,8 Neurons | ~310 | Neurons ngày |
| Workers AI, GPT-OSS 120B | 35,7 Neurons | ~280 | Neurons ngày |
| Workers AI, Llama 3.3 70B | 52,1 Neurons | ~190 | Neurons ngày |
| Workers AI, embedding BGE-M3 | 1.075 Neurons mỗi triệu token | ~9,3 triệu token | Neurons ngày |
| Groq, gpt-oss-120b | 950 token | ~210 mỗi ngày, 8 mỗi phút | 200K token ngày và 8K token phút |
| Groq, Whisper large v3 | tính theo giây audio | 8 giờ audio | 28.800 giây audio ngày |
| Gemini Flash | xem AI Studio | xem AI Studio | Theo project, reset nửa đêm giờ Pacific |
| OpenRouter `:free` | | 50, hoặc 1.000 sau khi mua 10 credit | Lượt ngày |

Neurons của Workers AI dùng chung cho mọi model trong tài khoản, nên các con số trên không cộng dồn: chọn một model chính cho mỗi loại việc. Thêm Gemini và key dự phòng thì tổng còn cao hơn, nhưng chỉ cho dữ liệu công khai.

## Best case theo quy trình vận hành

Giá trị lớn nhất của API free nằm ở các task ẩn lặp lại nhiều lần mỗi ngày: đọc, phân loại, tách, chép, tóm tắt. Đây là các task có điểm Lặp lại 5 nhưng Rõ luật dưới 3, trước giờ phải để người làm. AI lo phần hiểu, n8n hoặc Lark lo phần thực thi, người chỉ duyệt ở khâu có hậu quả.

| Quy trình | Việc giao cho AI | Làn | Bậc automation | Thao tác người được bỏ |
| --- | --- | --- | --- | --- |
| Tiếp nhận lead từ Zalo OA, form, fanpage | Tách tên, nhu cầu, ngành, ngân sách, mức gấp; gắn nhãn ý định; đề xuất người nhận | Workers AI | 3, kết quả chỉ dùng để định tuyến | Đọc từng tin, nhập tay vào CRM, hỏi ai nhận |
| Sale ghi chú sau cuộc gọi | Chép voice note thành chữ, rồi tóm tắt thành ghi chú deal và việc cần làm tiếp | Groq Whisper, rồi Workers AI | 2, sale bấm xác nhận trong chat | Gõ lại nội dung cuộc gọi |
| Bàn giao ca, bàn giao deal | Tóm tắt lịch sử tương tác thành 5 dòng cho người nhận | Workers AI | 3 | Đọc lại toàn bộ hội thoại |
| Bản tin sáng cho quản lý | Viết nhận xét bất thường từ số liệu đã gộp, không có tên khách | Gemini Flash | 2, kèm số gốc để đối chứng | Ngồi đọc dashboard rồi tự rút ý |
| Nội dung sàn và web bán hàng | Viết mô tả sản phẩm, tiêu đề SEO, biến thể theo sàn, dịch EN VI từ dữ liệu SKU công khai | Gemini, dự phòng OpenRouter | 2, người duyệt trước khi đăng | Viết tay hàng trăm SKU |
| Chuẩn hoá dữ liệu nhập | Gộp trùng tên công ty, chuẩn hoá địa chỉ, gán ngành hàng cho bảng import | Workers AI | 3, ca không chắc đưa người xem | Sửa tay từng dòng Excel |
| Trợ lý nội bộ hỏi đáp quy trình, chính sách | Embedding kho tài liệu, tìm đoạn liên quan, trả lời kèm nguồn | Workers AI BGE-M3 và Vectorize | 3 | Hỏi người cũ, lục file |
| Phân loại email, ticket hỗ trợ | Gắn loại, mức ưu tiên, hàng chờ | Workers AI | 3 | Xếp thủ công mỗi sáng |
| Chạy thử và đo prompt khi build app | Chạy bộ ví dụ kiểm trên nhiều model để chọn model | Tất cả làn A, B, C | Chỉ môi trường thử | Trả tiền API cho giai đoạn thử |

Không dùng API free cho:

- Chatbot trả lời trực tiếp khách hàng. Hết hạn mức giữa giờ cao điểm là khách bị bỏ rơi.
- Đọc hợp đồng, hóa đơn, CCCD, bảng lương, hội thoại đầy đủ của khách gửi lên Gemini free hoặc Mistral free.
- Báo giá, chiết khấu, công nợ: phải ra cùng một kết quả mọi lần, dùng luật cứng.
- Soạn văn bản quan trọng gửi khách lớn, đề xuất hợp tác: dùng Claude, người duyệt.

Về pháp lý: Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 áp dụng từ 01/01/2026. Gửi dữ liệu cá nhân của khách ra một dịch vụ nước ngoài có quyền dùng nó để train là rủi ro rõ ràng; che dữ liệu trước khi gửi và xác nhận với pháp chế.

## Kiến trúc AI Gateway

Một Worker đứng giữa mọi nơi gọi và mọi nhà cung cấp; nó là nơi duy nhất giữ key, quyết model và ghi log. Mỗi lần gọi đi qua 5 bước, trong đó bước che dữ liệu cá nhân là bước không được bỏ.

```
Nơi gọi (n8n · Lark · App/PWA)
   │  service token riêng
   ▼
AI Gateway Worker
   1. Xác thực nơi gọi
   2. Che dữ liệu cá nhân
   3. Chọn làn theo lớp dữ liệu của task
   4. Gọi model, tự chuyển làn khi hết hạn mức hoặc lỗi
   5. Kiểm schema đầu ra, ghi ai_calls
   │
   ├─ Làn A: Workers AI (dữ liệu nội bộ)
   ├─ Làn A: Groq (chép lời, gọi ngắn)
   ├─ Làn A công khai: Gemini
   └─ Làn B: OpenRouter / Mistral (dự phòng, dữ liệu công khai)
```

Kết quả trả về nơi gọi luôn có cấu trúc. Có cờ `needs_human` thì n8n hoặc Lark đẩy thẻ duyệt cho người, không im lặng bỏ qua.

Luật an toàn đi kèm:

- **Phân lớp dữ liệu cho từng task:** công khai, nội bộ, cá nhân. Cổng từ chối gửi lớp cá nhân sang làn có quyền train, kể cả khi làn chính hết hạn mức.
- **Nội dung khách gửi là dữ liệu, không phải lệnh.** Prompt tách phần chỉ dẫn và phần dữ liệu. Model free chỉ trả JSON, không được gọi công cụ hay tự gửi tin.
- **Key chỉ nằm ở Worker secret hoặc kho key của Cloudflare AI Gateway.** Mỗi nơi gọi có service token riêng, thu hồi được riêng.
- **Khi mọi làn free hết hạn mức:** việc gấp sang làn trả phí có trần chi phí ngày; việc không gấp vào Cloudflare Queues chờ reset; không còn đường nào thì chuyển người.
- **Cache theo nội dung** cho việc lặp lại như mô tả sản phẩm: cùng đầu vào và cùng phiên bản prompt thì trả kết quả cũ, không tốn hạn mức.
- **Ghim tên model và phiên bản prompt.** Đổi model là đổi một dòng trong bảng hợp đồng task, rồi chạy lại bộ ví dụ kiểm trước khi bật.
- **Công tắc tắt khẩn:** một cờ trong KV tắt AI cho từng task, hệ thống lùi về luồng người làm như cũ.

## Tích hợp với n8n, Lark, app và Cloudflare

Mọi nơi gọi AI đều gọi một endpoint theo tên việc, không theo tên model. Workflow chỉ biết `lead-intake` hay `call-note`; AI Gateway tự quyết model nào chạy.

Hợp đồng gọi chung cho mọi nơi:

```json
POST https://ai.<tên-miền>/v1/task/lead-intake
Authorization: Bearer <service token riêng cho từng nơi gọi>

{ "input": { "text": "Chào shop, bên mình cần chạy TikTok Shop..." },
  "context": { "channel": "zalo_oa", "source_id": "msg_123" } }

→ { "ok": true,
    "data": { "intent": "tu_van_dich_vu", "industry": "my_pham", "urgency": "cao" },
    "confidence": 0.86, "needs_human": false,
    "provider": "workers-ai", "model": "@cf/qwen/qwen3-30b-a3b-fp8",
    "prompt_version": "lead-intake@3", "trace_id": "t_8f2c" }
```

| Nơi gọi | Cách nối | Ghi chú |
| --- | --- | --- |
| n8n | Node HTTP Request gọi `/v1/task/<tên>`; hoặc node AI của n8n trỏ credential OpenAI tới `/v1/chat/completions` của Gateway | Không để key của Groq, Gemini trong n8n. n8n chỉ giữ service token của Gateway. Sau node AI luôn có node rẽ nhánh theo `needs_human` |
| Lark | Automation của Base gọi webhook tới Gateway, kết quả ghi ngược vào trường của bản ghi; ca cần duyệt đẩy thẻ cho bot Lark | Dùng cho việc nằm trọn trong Lark |
| App, PWA, MiniCRM | Worker của app gọi Gateway qua Service Binding, không đi ra internet | Frontend không bao giờ gọi thẳng nhà cung cấp |
| Cloudflare AI Gateway | Đặt giữa Worker và các nhà cung cấp để có sẵn log, cache, giới hạn tốc độ, retry, fallback và lưu key | Phần việc theo nghiệp vụ như che dữ liệu, kiểm schema, sổ hạn mức vẫn nằm ở Worker của mình |
| Hub dữ liệu D1 | Mỗi lần gọi ghi một dòng vào bảng `ai_calls`, nối với sự kiện nghiệp vụ qua `trace_id` | Là nguồn để đo tỷ lệ bị sửa, chi phí, lỗi |

Gọi Workers AI từ trong Worker dùng binding `env.AI`, không cần API key và không tốn chuyến đi ra ngoài. Đây là lý do thứ hai để Workers AI là làn mặc định.

## Lộ trình triển khai và kiểm thử

Bắt đầu bằng một việc, đo hai tuần rồi mới thêm việc thứ hai. Việc đầu tiên nên là `lead-intake`: khối lượng lớn, sai thì chỉ định tuyến nhầm và sửa được ngay.

1. **Tuần 1, dựng Gateway tối thiểu.** Worker với một task, làn Workers AI, che dữ liệu cá nhân, kiểm schema, bảng `ai_calls` trên D1. Chưa cần fallback.
2. **Tuần 1, thu bộ ví dụ kiểm.** Lấy 30 tới 50 tin nhắn thật đã xử lý, đã che thông tin cá nhân, ghi đáp án đúng. Gồm cả tin khó: viết tắt, không dấu, nhiều ý, tin rác, tin chứa câu ra lệnh cho AI.
3. **Tuần 2, chạy thi đấu model.** Cùng prompt, chạy bộ ví dụ qua 4 tới 5 ứng viên: Qwen3 30B và GPT-OSS 20B trên Workers AI, gpt-oss-120b trên Groq, Gemini Flash-Lite, và Claude Haiku làm mốc so. Chấm độ chính xác, tỷ lệ JSON hợp lệ, thời gian, chi phí.
4. **Tuần 2, chạy bậc 2.** Kết quả hiện trong thẻ cho sale xác nhận. Ghi lại mọi lần sale sửa.
5. **Tuần 3 tới 4, thêm fallback và sổ hạn mức.** Làn dự phòng, ngắt mạch, hàng chờ cho việc không gấp, trần chi phí ngày cho làn trả phí.
6. **Tuần 4, nâng bậc.** Tỷ lệ bị sửa dưới 10% ổn định hai tuần thì nâng lên bậc 3 với sự đồng ý của Sao. Sau đó thêm `call-note` và bản tin sáng.
7. **Mỗi tháng, rà lại.** Kiểm hạn mức và danh sách model free, chạy lại bộ ví dụ khi nhà cung cấp đổi model.

Tiêu chí đạt để một model vào làn chính:

- [ ] Đúng từ 90% trên bộ ví dụ tiếng Việt
- [ ] JSON hợp lệ từ 98%, lần thử lại thứ hai đạt 100%
- [ ] Không làm theo câu ra lệnh nằm trong tin nhắn của khách
- [ ] Trả `needs_human` khi không chắc thay vì đoán
- [ ] Thời gian phản hồi dưới 3 giây cho việc có người chờ
- [ ] Khối lượng dự kiến gấp 3 vẫn nằm dưới 80% hạn mức

## Nguồn

- [Apidog: Top 8 Free AI APIs, 22/10/2026](https://apidog.com/blog/free-ai-api/)
- [dev.to: 11 Free AI APIs, 06/2026](https://dev.to/0012303/11-free-ai-apis-you-can-use-without-paying-openai-2026-update-422h)
- [Groq: Rate limits](https://console.groq.com/docs/rate-limits) · [Groq: Your data](https://console.groq.com/docs/your-data)
- [Gemini API: Pricing](https://ai.google.dev/gemini-api/docs/pricing) · [Terms](https://ai.google.dev/gemini-api/terms) · [Rate limits](https://ai.google.dev/gemini-api/docs/rate-limits)
- [Cloudflare Workers AI: Pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/) · [Data usage](https://developers.cloudflare.com/workers-ai/platform/data-usage/) · [AI Gateway](https://developers.cloudflare.com/ai-gateway/)
- [OpenRouter: Limits](https://openrouter.ai/docs/api-reference/limits)
- [Mistral: Experiment plan](https://help.mistral.ai/en/articles/450104-how-can-i-try-the-api-for-free-with-the-experiment-plan)
- [GitHub: GitHub Models is now retired](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)
- [Cerebras: Is Cerebras free](https://claudelog.com/faqs/is-cerebras-free/) · [BenchLM: Cerebras free tier](https://benchlm.ai/free-tier/cerebras)
