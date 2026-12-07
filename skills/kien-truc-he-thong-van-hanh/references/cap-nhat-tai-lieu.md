# Giao thức tự cập nhật tài liệu công cụ

n8n, Lark và các node Zalo thay đổi liên tục. Kiến thức trong các file `n8n.md`, `lark.md`, `pwa.md` là ảnh chụp tại ngày ghi ở cuối file này. Trước khi làm việc thật với các công cụ đó, phải kiểm lại tài liệu online.

## Khi nào kiểm

1. Skill được dùng lần đầu trong một phiên chat mới, và công việc của phiên có đụng tới n8n, Lark, node Zalo hoặc PWA → kiểm phần liên quan trước khi làm.
2. Chỉ kiểm công cụ nào phiên này sẽ dùng. Làm Lark thì không cần kiểm n8n.
3. Trong cùng một phiên chỉ kiểm một lần.
4. Bỏ qua bước kiểm nếu lần kiểm gần nhất của công cụ đó cách hôm nay dưới 3 ngày. Tìm ngày kiểm gần nhất ở ghi chú memory về skill này nếu có công cụ memory, hoặc ở file `docs/TOOLS_CHECKED.md` trong repo dự án nếu đang làm trong repo. Không tìm thấy ngày nào thì coi như chưa kiểm.
5. Luôn kiểm lại, bất kể ngày, khi gặp lỗi lạ, khi một lệnh hoặc node không chạy như file mô tả, hoặc khi Sao báo công cụ vừa cập nhật.

## Kiểm như thế nào

Nhanh, khoảng 3 tới 6 lượt tra cho mỗi công cụ, gộp các lượt tra vào cùng một lượt gọi. Mục tiêu là phát hiện thay đổi, không đọc lại toàn bộ.

**n8n**
- `https://docs.n8n.io/connect/connect-to-n8n-mcp-server.md` cho MCP server
- `https://docs.n8n.io/connect/n8n-cli.md` cho n8n CLI
- `https://docs.n8n.io/connect/n8n-api/authentication` cho public API
- Tìm "n8n release notes" để biết phiên bản mới nhất và thay đổi gãy
- Nếu đã nối được với instance: gọi công cụ lấy bối cảnh instance để biết phiên bản đang chạy

**Node Zalo cho n8n**
- Chạy `npm view n8n-nodes-zalo-platform version time.modified readme` và `npm view n8n-nodes-zalo-user-by-noti version time.modified readme` khi có shell. Trang npmjs.com thường chặn đọc trực tiếp, registry qua lệnh npm thì đọc được.
- `https://bot.zapps.me/docs/` cho tài liệu Zalo Bot Platform

**Lark**
- `https://github.com/larksuite/cli` cho lark-cli
- `https://open.larksuite.com/document` cho Open Platform API. Tra đúng trang của API sắp dùng.
- Help Center `https://www.larksuite.com/hc/en-US/` cho Base, Automations, Workflow, Base apps. Các trang này thường không đọc được bằng fetch, dùng web search với tên bài để lấy nội dung.
- `https://www.larksuite.com/en_us/plans` cho giới hạn theo gói

**PWA**
- Chỉ kiểm khi sắp build. Tra "web.dev PWA installability" và trang WebKit về web push và Add to Home Screen trên iOS.

## Sau khi kiểm

1. Nói với Sao trong một hai dòng: đã kiểm công cụ nào, có gì khác so với file trong skill. Không có gì khác thì nói không có gì khác.
2. Dùng thông tin mới cho công việc của phiên. Khi tài liệu online và file trong skill mâu thuẫn, tài liệu online thắng.
3. Ghi lại ngày kiểm vào nơi đã nêu ở mục trên để phiên sau biết mà bỏ qua.
4. Nếu thay đổi đủ lớn, ví dụ đổi lệnh, đổi cách xác thực, node bị gỡ hoặc đổi tên, đổi giới hạn quan trọng, thì đề xuất với Sao cập nhật lại file trong skill và đóng gói bản mới. Skill không tự sửa được chính nó giữa các phiên, nên bước này cần Sao đồng ý cài bản mới.

## Ngày chụp kiến thức

| Công cụ | Ngày kiểm | Phiên bản ghi nhận |
|---|---|---|
| n8n docs, MCP server, n8n CLI, public API | 10/11/2026 | Các tính năng MCP ghi mốc tới bản 2.36 |
| n8n-nodes-zalo-platform | 10/11/2026 | 2.2.0, sửa lần cuối 14/10/2026 |
| n8n-nodes-zalo-user-by-noti | 10/11/2026 | 0.1.0, sửa lần cuối 17/07/2026 |
| lark-cli | 10/11/2026 | Dòng 1.0.x, gói npm @larksuite/cli |
| Lark Base apps, Workflow | 10/11/2026 | Giới hạn theo gói mới có mốc từ nguồn bên thứ ba tháng 12/2025, trang chính thức chưa đọc được |
| PWA | 10/11/2026 | Đã đối chiếu phần iOS với một bài tổng hợp cập nhật tháng 3/2026 |
