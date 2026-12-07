# Làm việc với Claude Code: cách Sao và Claude phối hợp để ship nhanh

Cập nhật: 22/11/2026 · Hệ chuyên môn: Build app
Dùng cho skill: build-app-van-hanh, kien-truc-he-thong-van-hanh
Nguồn: tài liệu "The Claude Code Guide For Startups" của Anthropic (Sao gửi, 27 trang); repo affaan-m/ECC tại commit 4adeee6 (tên cũ everything-claude-code); repo codecrafters-io/build-your-own-x tại commit 94e4be4

## Kết luận

Năng suất không đến từ việc có model giỏi hơn, mà từ cách tổ chức quanh model: luật cố định nằm trong repo, quy trình nằm trong skill, việc kiểm nằm trong vòng lặp có điều kiện dừng, và bài học của dự án trước được ghi lại cho dự án sau. Trong cặp làm việc Sao và Claude, Sao giữ phần hiểu vấn đề, quyết định và nghiệm thu; Claude giữ phần cơ khí, khoảng 80% khối lượng, và tự kiểm trước khi báo xong.

## Năm luật từ các startup dùng Claude Code

Tài liệu của Anthropic tổng hợp từ hơn chục startup như ClickHouse, Clay, Commure, Heidi, Harvey. Diễn giải lại thành luật cho hệ của Sao:

| Luật | Ý chính | Áp vào cách Sao và Claude làm việc |
| --- | --- | --- |
| 1. Ai cũng ship được | Người hiểu vấn đề nhất làm bản đầu tiên, không chuyền ý tưởng qua nhiều người | Sao viết brief hoặc dựng bản thử thô; Claude không chờ đặc tả hoàn hảo mà dựng lát cắt chạy được để Sao bấm thử |
| 2. Tự động hóa việc nhàm | Agent làm phần cơ khí, người làm phần cần phán đoán | Claude tự chạy test, sửa lỗi build, viết tài liệu, dọn code cũ; chỉ hỏi Sao ở điểm quyết định |
| 3. Tin nhưng kiểm | Không tự động hóa được thứ không đo và kiểm được | Mỗi việc có điều kiện xong đo được; luật không đổi ghi vào CLAUDE.md; có bộ ví dụ chuẩn để chấm |
| 4. Xây để xây lại | Năng lực model đổi liên tục nên ít thứ là vĩnh viễn | Dám dựng lại phân hệ khi cách cũ thành gánh nặng; dựng bản mới song song, so bằng cùng bộ kiểm rồi mới thay |
| 5. Thử, dùng nội bộ, rồi mới bán | Làm agent cho chính mình trước, dùng tốt mới đưa thành sản phẩm cho khách | Phân hệ mới chạy cho Sao hoặc đội của Sao trước, rồi mới đóng gói cho khách |

## Các kỹ thuật cụ thể

**Ngữ cảnh và nơi đặt luật**

- `CLAUDE.md` ở gốc repo giữ những gì không được đổi: kiến trúc, ranh giới bảo mật, bất biến nghiệp vụ. Claude đọc nó đầu mỗi phiên. Một startup trong tài liệu ghi lại toàn bộ bất biến và cách chứng minh một thứ đúng, dài 567 dòng, sau khi thấy agent tự do viết code trông đúng nhưng lệch kiến trúc.
- `CLAUDE.md` trong thư mục con giữ quy ước riêng của thư mục đó.
- Skill giữ quy trình theo yêu cầu, chỉ nạp khi cần. Kho kiến thức dùng chung giống cách một startup giữ repo skill làm nền để mở phiên mới nhanh; chấp nhận ngữ cảnh hơi cũ miễn agent kiểm lại được.
- Claude không hiểu thứ nó không thấy: nối nguồn sự thật qua MCP hoặc CLI. CLI thường tốn ít token hơn khi đã có công cụ dòng lệnh tốt như `gh`, `wrangler`, `psql`.

**Sáu mẫu điều phối nhiều agent**

| Mẫu | Khi dùng | Ví dụ trong hệ của Sao |
| --- | --- | --- |
| Phân loại rồi giao | Việc đến cần chuyển đúng người xử lý | Lead vào phân loại rồi giao sale hoặc bot |
| Chia ra rồi gộp | Khối lượng lớn đọc song song | Đọc 50 hợp đồng, mỗi agent một phần rồi tổng hợp |
| Kiểm chéo đối kháng | Cần độ tin cậy cao | Một agent viết, ba agent soi lỗi bảo mật, logic, dữ liệu |
| Sinh nhiều rồi lọc | Cần ý tưởng | Sinh 20 tiêu đề, lọc theo tiêu chí, bỏ trùng |
| Thi đấu loại | Chọn phương án tốt nhất | So từng cặp bản thiết kế, người thắng vào vòng sau |
| Lặp tới khi xong | Có điều kiện dừng rõ | Sửa test chập chờn, chạy lại tới khi xanh hoặc chạm giới hạn lượt |

**Vòng lặp và bộ kiểm**

- Vòng lặp chỉ an toàn khi điều kiện dừng rõ và tự kiểm được, ví dụ chạy lại test tới khi qua.
- Giữ bộ ví dụ chuẩn có đáp án cho mỗi luồng AI quan trọng. Cập nhật đều để bắt trôi chất lượng và để đánh giá model mới. Không có bộ này là đang bay mù.
- Sửa nguyên lý, không sửa ví dụ: khi người duyệt chỉ ra lỗi, sửa phần chỉ dẫn sinh ra lỗi rồi chạy lại trên cả bộ chuẩn, không vá riêng ca đó. Giới hạn số ca cụ thể được đưa vào một lần sửa để tránh chỉ dẫn phình thành danh sách vá.
- Hook là cổng cứng chạy mọi lần bất kể model nghĩ gì: chặn ghi file sai lint, bắt test qua trước commit, gỡ bí mật trước khi gửi ra ngoài.

**Xây lại an toàn**

- Dùng git worktree để có bản mới chạy cạnh bản cũ, cùng một repo, mỗi bản một nhánh. Chạy cùng bộ kiểm cho cả hai, bản mới thắng mới gộp.
- Việc lớn bắt đầu bằng chế độ lên kế hoạch: Claude đọc code và đề xuất cách làm trước khi viết dòng nào. Đây là chỗ rẻ nhất để chặn một lần dựng lại đi lệch kiến trúc.
- Dựng lại chưa xong khi đường mới chạy, mà khi đường cũ đã gỡ hết.

## Quy trình phát triển rút từ ECC

ECC là bộ khung lớn cho Claude Code: khoảng 307.800 sao, giấy phép MIT, bản 2.2.3 ngày 01/10/2026, gồm 72 agent, 328 skill, 99 lệnh, hook và bộ luật theo ngôn ngữ. Không cài nguyên bộ (lý do ở mục Kết quả kiểm). Lấy phần phương pháp:

1. **Tìm trước khi viết.** Trước mọi tính năng mới: tìm trong repo, tìm gói trên npm, tìm MCP và skill có sẵn, tìm repo mã nguồn mở giải quyết được từ 80% trở lên. Quyết định theo bảng:

   | Tín hiệu | Hành động |
   | --- | --- |
   | Khớp đúng, được duy trì, giấy phép MIT hoặc Apache | Dùng luôn |
   | Khớp một phần, nền tốt | Dùng và viết lớp bọc mỏng |
   | Nhiều thứ khớp yếu | Ghép hai ba gói nhỏ |
   | Không có gì hợp | Tự viết, nhưng dựa trên những gì đã tìm |

2. **Lên kế hoạch.** Chia pha, nêu phụ thuộc và rủi ro.
3. **Test trước.** Đỏ, xanh, rồi dọn. Luật nghiệp vụ phải có test.
4. **Soát code ngay sau khi viết.** Sửa hết mức nghiêm trọng và cao.
5. **Vòng kiểm sáu pha trước khi báo xong:** build, kiểm kiểu, lint, test kèm độ phủ, quét bảo mật, đọc lại diff. Báo riêng phần kiểm ở môi trường thật: qua ở máy local không có nghĩa là đã qua ở môi trường thật; ghi rõ đã kiểm hay chưa, thiếu quyền gì.
6. **Commit có mô tả rõ**, chỉ xin soát khi mọi kiểm tự động đã xanh.

**Danh sách kiểm bảo mật trước mỗi commit:** không có bí mật trong code; mọi đầu vào được kiểm; truy vấn tham số hóa; chống XSS và CSRF; xác thực và phân quyền đã kiểm; có giới hạn tốc độ ở mọi endpoint; thông báo lỗi không lộ dữ liệu. Thấy lỗi bảo mật thì dừng, sửa mức nghiêm trọng trước, xoay vòng mọi bí mật có thể đã lộ, rồi rà toàn bộ code tìm lỗi tương tự.

**Phân vai agent đáng mượn:** người lập kế hoạch, kiến trúc sư, người soát code, người soát bảo mật, người dẫn test trước, người săn lỗi bị nuốt im lặng, người tối ưu hiệu năng, người cập nhật tài liệu. Với dự án của Sao, đây là các vai Claude lần lượt đảm nhận trong một phiên hoặc tách thành subagent cho việc lớn.

**Học liên tục, phiên bản của Sao.** ECC ghi lại hành vi qua hook thành các "bản năng" nhỏ: mỗi cái một điều kiện và một hành động, có độ tin cậy từ 0,3 tới 0,9, có bằng chứng, có phạm vi dự án hoặc toàn cục; thấy lặp ở hai dự án trở lên thì nâng lên toàn cục rồi gom thành skill. Hệ của Sao làm cùng ý tưởng nhưng không cần hook chạy ngầm:

- Bài học của từng dự án ghi vào `references/bai-hoc-thuc-chien.md` của skill build app, kèm gốc lỗi và luật để không lặp lại.
- Bài học gặp ở hai dự án trở lên thì đưa thành luật trong skill và chi tiết vào kho.
- Mỗi bài học ghi nguồn: dự án nào, ngày nào, bằng chứng gì.

## build-your-own-x: thư viện học để hiểu sâu

Repo tổng hợp 414 hướng dẫn tự dựng lại các công nghệ nền, chia 30 nhóm: database, web server, git, search engine, bot, front-end framework, ngôn ngữ lập trình, regex, template engine, mạng nơ ron, blockchain, Docker, hệ phân tán. Giấy phép tài liệu mở, quét sạch.

Dùng nó để hiểu cơ chế khi phải ra quyết định kiến trúc hoặc gỡ lỗi sâu, không phải để tự viết lại các thành phần đó cho sản phẩm. Những bài đáng đọc với stack TypeScript và Cloudflare của Sao:

| Khi cần hiểu | Bài nên đọc |
| --- | --- |
| Cơ sở dữ liệu lưu và tìm dữ liệu thế nào, vì sao cần index | Nhóm Database, bài Dagoba về graph database viết bằng JavaScript |
| Web server, middleware, router hoạt động ra sao | Nhóm Web Server, các bài Node.js dựng server và dựng lại Express |
| Bot Telegram, bot chat | Nhóm Bot, bài bot Telegram bằng Node.js |
| Framework giao diện, virtual DOM | Nhóm Front-end Framework, bài Didact dựng lại React |
| Git và lịch sử phiên bản | Nhóm Git, bài Gitlet |
| Tìm kiếm toàn văn | Nhóm Search Engine |
| Hàng đợi, đồng thuận, nhân bản | Nhóm Distributed Systems, đọc cùng tài liệu 04 về thuật toán scale |

## Nhịp phối hợp Sao và Claude

1. Sao giao việc kèm mục tiêu và tiêu chí xong. Việc lớn thì qua phiếu brief.
2. Claude nạp bộ ba skill lõi, đọc đúng file kho cần, kiểm repo ngoài nếu phải cài.
3. Claude lên kế hoạch ngắn. Việc tốn kém hoặc mơ hồ thì hỏi trước. Việc rõ thì làm luôn.
4. Claude làm theo lát cắt dọc, test trước, tự chạy vòng kiểm sáu pha.
5. Claude báo kết quả kèm đã thử ở đâu, chưa thử ở đâu, và việc Sao cần nghiệm thu.
6. Có bài học thì ghi ngay vào kho và skill theo luật cập nhật ba nơi.

## Kết quả kiểm

| Repo | Kết luận | Ghi chú |
| --- | --- | --- |
| affaan-m/ECC @ 4adeee6 | Vàng | MIT, không có script tự chạy khi cài. Nhưng plugin gắn 28 hook vào mọi sự kiện của Claude Code, từ đầu phiên tới mỗi lần ghi file, viết dạng lệnh node nhúng một dòng khó đọc; lời chào khi cài có quảng cáo nhà tài trợ hạ tầng GPU; tệp `.mcp.json` tự chạy `chrome-devtools-mcp` qua npx. Không cài nguyên bộ. Chỉ chép tay skill riêng lẻ đã đọc kỹ nếu thật cần |
| codecrafters-io/build-your-own-x @ 94e4be4 | Xanh | Chỉ là danh sách liên kết, không có mã chạy |
