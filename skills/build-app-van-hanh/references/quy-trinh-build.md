# Quy trình build từ Build Brief tới chạy thật

## Mục lục
1. Chất vấn Build Brief
2. Cấu trúc repo và tệp trạng thái
3. Chia lát cắt
4. Vòng build một lát
5. Test
6. Môi trường và bí mật
7. Triển khai
8. Nghi thức mỗi phiên
9. Khi build bị kẹt

## 1. Chất vấn Build Brief

Trước khi viết dòng code nào, đọc hết Build Brief và tìm:

- Thực thể hoặc trường được nhắc ở luồng nhưng không có trong mô hình dữ liệu.
- Luật viết chưa kiểm thử được, có từ như linh hoạt, phù hợp, thông minh.
- Tình huống ngoại lệ chưa có cách xử lý.
- Phụ thuộc bên ngoài chưa được xác nhận: API, quyền, tài khoản, hạn mức.
- Chỗ ghi chưa chốt.

Gom thành một lượt hỏi, xếp theo mức chặn việc. Câu nào không chặn lát cắt đầu tiên thì ghi lại và làm tiếp. Nếu bộ skill Matt Pocock đã cài, dùng `/grill-me` hoặc `/grill-with-docs` cho bước này, vì chúng hỏi tới khi hết nhánh mơ hồ và ghi luôn thuật ngữ vào GLOSSARY.md.

## 2. Cấu trúc repo và tệp trạng thái

```
<dự án>/
  CLAUDE.md              # luật làm việc cho Claude trong repo này
  docs/
    BUILD_BRIEF.md       # bản đã duyệt, nguồn sự thật về phạm vi
    HANDOFF.md           # trạng thái hiện tại, đọc đầu tiên mỗi phiên
    DECISIONS.md         # quyết định và lý do
    GLOSSARY.md          # thuật ngữ nghiệp vụ, tên thực thể, tên sự kiện
    RUNBOOK.md           # tài liệu vận hành một trang
    TOOLS_CHECKED.md     # ngày kiểm tài liệu công cụ, repo đã kiểm
  CHANGELOG.md
  VERSION
  apps/web/              # giao diện PWA
  apps/api/              # Workers
  packages/domain/       # luật nghiệp vụ thuần, có test, không phụ thuộc hạ tầng
  packages/events/       # từ điển sự kiện và hàm ghi log
  db/migrations/
  automation/n8n/        # JSON workflow đã xuất
  automation/lark/       # mô tả automation và cấu trúc Base
  agents/                # định nghĩa agent, prompt, bộ ví dụ kiểm
  tests/
```

`HANDOFF.md` luôn có 6 mục: phiên bản đang chạy, giai đoạn đang làm, việc dở, việc chờ Sao, các ID quan trọng như URL, mã database, mã workflow, và lỗi đã biết. Không bao giờ ghi token, mật khẩu, khóa vào bất kỳ tệp nào trong repo.

Luật nghiệp vụ nằm trong `packages/domain`, tách khỏi giao diện và hạ tầng. Nhờ vậy test nhanh, và khi đổi nơi lưu dữ liệu thì luật không đổi.

## 3. Chia lát cắt

Mỗi lát cắt là một việc người dùng làm được từ đầu tới cuối. Ví dụ với một MiniCRM:

1. Lead vào từ form thì xuất hiện trong danh sách và có người sở hữu.
2. Người sở hữu nhận tin trên chat và bấm nhận.
3. Lead quá 2 giờ chưa xử lý thì trưởng nhóm được báo.
4. Quản lý nhận bản tin pipeline mỗi sáng.
5. Dashboard pipeline ba lớp.

Mỗi lát ghi: người dùng thấy gì, thực thể và sự kiện liên quan, kịch bản nghiệm thu, phụ thuộc. Xếp thứ tự theo các đợt trong Build Brief. Lát đầu tiên nên chạm đủ mọi lớp của hệ thống dù rất mỏng, để lộ sớm vấn đề hạ tầng.

Nếu có bộ skill Matt Pocock: `/to-spec` biến hội thoại thành spec, `/to-tickets` chẻ thành các ticket kiểu lát cắt có quan hệ chặn nhau, `/implement` build từ spec hoặc ticket và tự gọi tdd rồi code-review.

## 4. Vòng build một lát

1. Viết kịch bản nghiệm thu của lát thành các bước kiểm cụ thể.
2. Mô hình dữ liệu và migration cho phần lát cần.
3. Test cho luật nghiệp vụ, thấy test đỏ.
4. Viết luật cho test xanh.
5. API và phân quyền.
6. Giao diện tối thiểu cho luồng.
7. Ghi sự kiện ở mọi thao tác có nghĩa.
8. Tự chạy kịch bản nghiệm thu trên môi trường thử.
9. Rà lại diff: có gì thừa, có bí mật lọt vào không, có lệch Build Brief không.
10. Cập nhật CHANGELOG, VERSION, HANDOFF.

Không gộp nhiều lát vào một lần thay đổi. Lát nào xong thì chạy được và giao được.

## 5. Test

| Loại | Phủ cái gì | Bắt buộc |
|---|---|---|
| Test luật | Máy trạng thái, tính toán, phân quyền, chống trùng, gộp khách hàng | Có |
| Test đầu nối | Webhook vào với dữ liệu mẫu thật, gồm cả dữ liệu bẩn và gửi trùng | Có cho mỗi đầu nối |
| Test luồng | Các kịch bản nghiệm thu chính, chạy trên trình duyệt | Cho luồng tạo tiền |
| Kiểm tay | Giao diện, cảm giác dùng trên điện thoại thật | Trước mỗi lần giao |
| Kiểm UX, UI | Ma trận thiết bị, cử chỉ, thời gian phản hồi, trạng thái lỗi, cập nhật | Theo `kiem-thu-ux-ui.md`, trước mỗi lần giao |
| Bảo mật, chịu tải | Quyền truy cập chéo, chèn mã, giới hạn tần suất, header, bí mật | Theo skill `bao-mat-stress-test` (`references/stress-test-bao-mat.md`), trước khi mở cho người ngoài và mỗi đợt lớn |

Repo nào cũng có `docs/TEST_PLAN.md` (chép từ `kiem-thu-ux-ui.md`) và `docs/SECURITY_TESTS.md` (chép từ `bao-mat-stress-test/references/stress-test-bao-mat.md`), cập nhật theo dự án.

Dữ liệu test lấy từ bản đồ tình huống của Build Brief, gồm ngoại lệ và đi lùi. Lưu lại các webhook thật đã nhận, đã che thông tin cá nhân, làm bộ dữ liệu mẫu.

Automation trên n8n: test bằng pin data hoặc dữ liệu giả, không gửi tin thật cho khách. Agent: có bộ ví dụ kiểm riêng, xem `he-agent.md`.

## 6. Môi trường và bí mật

- Hai môi trường tách nhau: thử và thật. Database, bot, nhóm chat, workflow đều có bản thử.
- Bí mật để trong kho bí mật của nền tảng, ví dụ secret của Workers, credential của n8n. Tệp `.env` nằm trong `.gitignore`, có `.env.example` chỉ chứa tên biến.
- Sao tự nhập bí mật. Không yêu cầu dán vào chat.
- Dữ liệu khách thật không dùng ở môi trường thử.

## 7. Triển khai

0. Kiểm cổng phát hành trong SKILL.md. Có app Android: phát hành bằng một lệnh (lấy bản build CI, ghi `version.json` có ngày, deploy trang tải), rồi thử cài đè từ bản cũ nhất.
1. Triển khai lên môi trường thử, chạy đủ kịch bản nghiệm thu.
2. Sao lưu trước khi đụng môi trường thật.
3. Migration chạy theo hướng không phá: thêm trước, chuyển dữ liệu, bỏ cột cũ ở lần sau.
4. Triển khai môi trường thật vào giờ ít người dùng, có cách quay lại ghi sẵn trong CHANGELOG.
5. Chạy song song với cách làm cũ 1 tới 2 tuần cho hệ thống thay thế quy trình đang chạy.
6. Bật giám sát: lỗi API, đầu nối hỏng, tin gửi thất bại, đối soát lệch, chi phí vượt trần.
7. Viết RUNBOOK một trang và giao cho người sở hữu hệ thống phía doanh nghiệp.

Mẫu một dòng CHANGELOG:

```
## v0.4.1 — 2026-11-20
- Thành phần: api / nhắc việc
- Thay đổi: không nhắc khách vào Chủ nhật
- Lý do: Sao yêu cầu sau tuần chạy thử
- Ảnh hưởng dữ liệu: không
- Cách quay lại: triển khai lại v0.4.0
```

## 8. Nghi thức mỗi phiên

Đầu phiên:
1. Đọc HANDOFF.md và 5 mục cuối của CHANGELOG.
2. Tóm tắt lại trong 3 dòng cho Sao: đang ở đâu, việc dở, sẽ làm gì.
3. Nếu phiên đụng n8n, Lark, PWA: chạy giao thức kiểm tài liệu của skill kiến trúc.

Cuối phiên:
1. Ghi CHANGELOG, tăng VERSION.
2. Cập nhật HANDOFF: việc dở, việc chờ Sao.
3. Ghi quyết định mới vào DECISIONS.
4. Nếu bộ skill Matt Pocock đã cài, `/handoff` giúp gói phần còn dở cho phiên sau.

## 9. Khi build bị kẹt

- Sao báo lỗi trên điện thoại: đọc `event_log` trước (sự kiện thất bại có lý do, số lần bấm, phiên bản app), đo từng bước nếu là chậm. Hai lỗi khó nhất của Love Language tìm ra gốc trong vài phút nhờ log.
- Lỗi khó: dừng đoán. Tái hiện lỗi ổn định, thu hẹp phạm vi, đặt giả thuyết, kiểm từng giả thuyết. Skill diagnosing-bugs của Matt Pocock đi theo đúng trình tự này.
- Đối chiếu `bai-hoc-thuc-chien.md`: lỗi đó đã từng gặp chưa.
- Câu hỏi thiết kế chưa rõ: dựng bản mẫu dùng xong bỏ để trả lời đúng một câu hỏi, không dựng tiếp trên bản mẫu đó.
- Thư viện không chạy như nhớ: tra tài liệu hiện hành, không thử mò.
- Thử ba cách vẫn không qua: dừng lại, báo Sao đã thử gì, kết quả ra sao, và các lựa chọn.
- Phát hiện Build Brief sai hoặc thiếu: quay lại skill kiến trúc, không tự vá bằng giả định.
