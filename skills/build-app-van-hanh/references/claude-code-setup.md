# Setup Claude Code và bộ skill Matt Pocock

Đọc file này khi dựng môi trường làm việc cho một dự án, hoặc khi Sao hỏi cách để Claude làm việc hiệu quả hơn. Tính năng của Claude Code đổi nhanh, tra `https://docs.claude.com` hoặc hỏi agent hướng dẫn Claude Code khi cần chi tiết lệnh.

## Mục lục
1. Năm lớp cấu hình
2. CLAUDE.md
3. Quyền và an toàn
4. Bộ skill Matt Pocock
5. Plugin và MCP cho bộ công cụ của Sao
6. Thói quen làm việc hiệu quả
7. Checklist setup một dự án mới

## 1. Năm lớp cấu hình

| Lớp | Là gì | Dùng để |
|---|---|---|
| CLAUDE.md | Tệp chỉ dẫn Claude đọc đầu mỗi phiên | Luật của dự án, lệnh hay dùng, điều cấm |
| Skill | Gói hướng dẫn nạp khi cần | Quy trình lặp lại, kiến thức chuyên môn |
| Subagent | Agent phụ có ngữ cảnh riêng | Việc tìm kiếm rộng, rà soát độc lập, chạy song song |
| Hook | Lệnh tự chạy theo sự kiện | Chạy format, test, chặn lệnh nguy hiểm |
| MCP | Kết nối tới hệ thống ngoài | n8n, Lark, database, trình duyệt |

Thứ tự đầu tư: CLAUDE.md trước, rồi skill, rồi MCP. Hook và subagent thêm khi thấy một việc lặp lại nhiều lần.

## 2. CLAUDE.md

Ngắn, cụ thể, chỉ chứa điều Claude không tự suy ra được từ code. Mẫu cho dự án của Sao:

```markdown
# <Tên dự án>

## Bối cảnh
Một hai câu: hệ thống này là gì, ai dùng.

## Đọc trước khi làm
- docs/HANDOFF.md cho trạng thái hiện tại
- docs/BUILD_BRIEF.md cho phạm vi
- docs/GLOSSARY.md cho thuật ngữ

## Lệnh
- Chạy thử: ...
- Test: ...
- Triển khai môi trường thử: ...

## Luật
- Luật nghiệp vụ nằm ở packages/domain và phải có test.
- Mọi thao tác có nghĩa ghi sự kiện qua packages/events.
- Không đổi thực thể, chỉ số, luật trạng thái khi chưa cập nhật Build Brief.
- Tiếng Việt cho mọi chữ người dùng thấy.

## Cấm
- Không ghi token, khóa, mật khẩu vào repo.
- Không triển khai môi trường thật khi chưa được Sao đồng ý.
- Không gửi tin ra ngoài cho người thật khi test.

## Cuối mỗi phiên
Cập nhật CHANGELOG.md, VERSION, docs/HANDOFF.md.
```

Giữ dưới khoảng 100 dòng. Mỗi lần Claude làm sai cùng một kiểu hai lần, thêm một dòng luật. Mỗi quý rà lại và bỏ dòng không còn đúng. Thuật ngữ nghiệp vụ để ở GLOSSARY.md, không nhồi vào CLAUDE.md.

## 3. Quyền và an toàn

- Để chế độ hỏi trước khi chạy lệnh có tác động. Chỉ cho phép sẵn các lệnh an toàn và hay dùng như test, lint, đọc git.
- Không dùng chế độ bỏ qua toàn bộ bước xin quyền trên máy có dữ liệu thật hay khóa thật.
- Bí mật để ngoài repo. Chặn Claude đọc các tệp bí mật bằng luật từ chối trong cấu hình quyền.
- Làm việc trên nhánh riêng, commit nhỏ, để quay lại được.
- Mọi plugin, skill, MCP từ bên ngoài đi qua `kiem-tra-repo` trước khi cài. Chú ý đặc biệt tới hook, vì hook tự chạy lệnh trên máy.
- MCP nối tới hệ thống thật: cấp quyền hẹp nhất đủ việc, ưu tiên chỉ đọc.

## 4. Bộ skill Matt Pocock

Repo `mattpocock/skills`, giấy phép MIT, là bộ skill kỹ thuật phần mềm cho agent. Đã quét tĩnh ngày 10/11/2026 tại commit 4ae2317: không có hook, không có tệp nhị phân, không phát hiện đáng ngờ.

Cài trên Claude Code:

```
claude plugin install mattpocock-skills@claude-plugins-official
```

Chỉ chọn một đường cài. Cài cả plugin lẫn sao chép tệp sẽ có mỗi skill hai lần. Sau khi cài, chạy `/setup-matt-pocock-skills` một lần cho mỗi repo để khai báo nơi quản ticket, nhãn, và nơi lưu tài liệu.

Dùng skill nào ở bước nào của quy trình build:

| Bước | Skill | Làm gì |
|---|---|---|
| Chưa biết dùng skill nào | `/ask-matt` | Chỉ đường tới skill phù hợp |
| Chất vấn Build Brief | `/grill-me`, `/grill-with-docs` | Hỏi tới khi hết nhánh mơ hồ. Bản with-docs ghi luôn GLOSSARY.md và các quyết định kiến trúc |
| Việc lớn, nhiều quyết định | `/wayfinder` | Lập bản đồ các quyết định, giải từng cái |
| Từ hội thoại ra spec | `/to-spec` | Viết spec và đưa lên nơi quản ticket |
| Chia việc | `/to-tickets` | Chẻ thành ticket kiểu lát cắt dọc có quan hệ chặn nhau |
| Build | `/implement`, `/implement-spec` | Build từ spec hoặc ticket, dùng tdd và kết thúc bằng code-review |
| Viết code có test | tdd | Vòng đỏ, xanh, sửa gọn, từng lát cắt dọc |
| Câu hỏi thiết kế chưa rõ | prototype | Bản mẫu dùng xong bỏ để trả lời một câu hỏi |
| Lỗi khó | diagnosing-bugs | Vòng chẩn đoán có pha |
| Tra cứu | research | Tra từ nguồn gốc, lưu tệp có trích dẫn |
| Mô hình nghiệp vụ | domain-modeling | Mài mô hình theo thuật ngữ và quyết định đã có |
| Thiết kế module | codebase-design, `/improve-codebase-architecture` | Module sâu, đường nối gọn |
| Rà code | code-review | Rà theo chuẩn repo và độ khớp với spec |
| Pull request | pr | Khuôn nội dung, có bằng chứng trước sau |
| Việc chỉ người làm được | wizard | Sinh hướng dẫn tương tác cho các bước tay |
| Cuối phiên | `/handoff`, `/retro` | Gói phần dở cho phiên sau, đề xuất cải thiện môi trường |
| Câu hỏi cần người khác trả lời | `/to-questionnaire` | Biến thành bảng hỏi gửi cho đúng người |
| Viết tài liệu cho agent | writing-for-agents | Cách viết skill, CLAUDE.md |

Skill có dấu gạch chéo là do người gõ. Skill không có dấu là Claude tự nạp khi việc khớp.

Khớp với bộ skill của Sao: Build Brief của skill kiến trúc đóng vai spec. Dùng `/grill-with-docs` để chất vấn Build Brief, `/to-tickets` để chẻ theo các đợt, `/implement` để build. Khi quy ước của bộ Matt Pocock và Build Brief khác nhau về phạm vi, dữ liệu, chỉ số thì Build Brief thắng.

Các skill này cần Claude Code. Trong chat thường không có chúng, khi đó làm theo đúng trình tự trong `quy-trinh-build.md`, vốn đã viết theo cùng tinh thần.

## 5. Plugin và MCP cho bộ công cụ của Sao

| Công cụ | Cách nối đề xuất | Ghi chú |
|---|---|---|
| n8n | Plugin chính thức `n8n-io/skills`, tự kèm kết nối MCP tới instance và xác thực OAuth | Cần bật Instance-level MCP trên n8n. Xem `n8n.md` của skill kiến trúc |
| Lark | lark-cli chính thức kèm bộ skill của nó, hoặc Lark MCP | Xem `lark.md` của skill kiến trúc |
| Cloudflare | Wrangler CLI | Đăng nhập do Sao tự làm |
| Chart | shadcn CLI với registry Mebius | Xem `dashboard-charts.md` |
| Web hiện đại | Modern Web Guidance | Đã có sẵn dạng skill trong Claude của Sao |
| Cloudflare | Plugin chính thức `cloudflare/skills` | Workers, Durable Objects, Wrangler |

Bảng đầy đủ các repo đã kiểm, kết luận và lệnh cài ở `kho-repo.md`.

Cài từng thứ khi dự án cần, không cài hết một lượt. Mỗi plugin thêm vào làm nặng ngữ cảnh mỗi phiên.

## 6. Thói quen làm việc hiệu quả

- Lập kế hoạch trước khi code với việc lớn. Duyệt kế hoạch rồi mới cho chạy.
- Một phiên một việc. Việc mới thì mở phiên mới, đọc HANDOFF.md để lấy ngữ cảnh.
- Cho Claude cách tự kiểm: lệnh test, lệnh chạy thử, ảnh chụp màn hình. Claude có vòng phản hồi thì tự sửa được nhiều hơn.
- Giao việc cụ thể: tệp nào, hành vi mong muốn, thế nào là xong.
- Việc tìm kiếm rộng hoặc rà soát độc lập giao cho subagent để giữ ngữ cảnh chính gọn.
- Thấy Claude đi sai hướng thì dừng sớm và nói lại, không chờ nó làm xong.
- Quy trình lặp lại ba lần thì đóng thành skill.

## 7. Checklist setup một dự án mới

- Repo tạo theo cấu trúc trong `quy-trinh-build.md`.
- CLAUDE.md viết theo mẫu, dưới 100 dòng.
- BUILD_BRIEF.md, HANDOFF.md, DECISIONS.md, GLOSSARY.md, CHANGELOG.md, VERSION đã có.
- `.gitignore` chặn tệp bí mật, có `.env.example`.
- Lệnh chạy thử và lệnh test chạy được.
- Quyền của Claude Code đã đặt: lệnh an toàn cho phép sẵn, tệp bí mật bị chặn đọc.
- Plugin và MCP cần cho dự án đã qua `kiem-tra-repo` và đã ghi vào TOOLS_CHECKED.md.
- Bộ Matt Pocock đã cài và đã chạy bước setup cho repo, nếu dùng.
- Môi trường thử và thật đã tách.

Ghi chú nguồn: Sao có gửi một video về setup Claude Code. Nội dung video chưa đọc được khi viết file này. Khi Sao cho biết các thiết lập cụ thể trong video, đối chiếu và bổ sung vào đây.
