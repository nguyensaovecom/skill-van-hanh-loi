# Cấu trúc phiếu và cách kiểm độ đầy đủ

## Dạng dữ liệu của một phiếu

Collection `briefs`, mỗi document:

```json
{
  "ten": "tên dự án, lặp lại từ fields.ten để hiện ở danh sách",
  "status": "nhap | san_sang",
  "updatedAt": "thời điểm ISO",
  "example": true,
  "fields": { "<khóa>": "chuỗi, hoặc mảng chuỗi với ô chọn nhiều" }
}
```

`example` chỉ có ở phiếu ví dụ. Khi Claude ghi phiếu, giữ đúng dạng này, cập nhật `updatedAt`, và chỉ dùng các khóa trong bảng dưới. Với ô chọn, dùng đúng chữ của lựa chọn như trên trang để ô sáng lên đúng.

## Các ô

Dấu sao là mục cần có.

| Mục | Khóa | Ô | Kiểu | Lựa chọn |
|---|---|---|---|---|
| 1 Tổng quan | `ten` * | Tên dự án | chữ | |
| | `loai` * | Đây là loại gì | chọn nhiều | App nội bộ, CRM, Dashboard, báo cáo, Web, landing page, PWA cài về điện thoại, Bot, automation, Hệ agent AI, Khác |
| | `muc_do` * | Mức độ cần làm | chọn một | Thử ý tưởng nhanh, Bản dùng thật nội bộ, Sản phẩm bán nhiều khách |
| | `lam_cho` | Làm cho ai | chữ | |
| | `mo_ta` * | Mô tả trong một hai câu | đoạn | |
| 2 Vấn đề | `van_de` * | Đang đau ở đâu | đoạn | |
| | `hien_tai` | Hiện đang xử lý bằng cách nào | đoạn | |
| | `thanh_cong` * | Thế nào là thành công | đoạn | |
| 3 Người dùng | `nguoi_dung` * | Ai dùng, mỗi vai bao nhiêu người | đoạn | |
| | `thiet_bi` | Dùng trên thiết bị nào | chọn nhiều | Điện thoại, Máy tính, Cả hai |
| | `noi_dung` | Dùng ở đâu, lúc nào | chữ | |
| 4 Việc chính | `luong_chinh` * | Ba việc quan trọng nhất người dùng làm | đoạn | |
| | `ngoai_le` | Chuyện rắc rối hay gặp | đoạn | |
| 5 Dữ liệu và kết nối | `du_lieu` | Dữ liệu hiện nằm ở đâu | chọn nhiều | Google Sheet, Lark Base, Haravan, KiotViet, CNV, Phần mềm kế toán, Chưa có gì, Khác |
| | `kenh` | Kênh cần nối | chọn nhiều | Zalo Bot, Zalo OA, ZBS, Zalo cá nhân, Lark, Telegram, Email, Sàn TMĐT, n8n |
| | `ket_noi` | Chi tiết kết nối | đoạn | |
| 6 Tự động và AI | `tu_dong` | Việc muốn hệ thống tự làm | đoạn | |
| | `ai` | Chỗ cần AI | chọn nhiều | Hiểu tin nhắn khách, Soạn nháp trả lời, Tóm tắt, Phân tích số, Đọc chứng từ, ảnh, Giọng nói, Chưa cần |
| | `nguoi_duyet` | Khâu bắt buộc có người duyệt | đoạn | |
| 7 Con số | `chi_so` | Ai cần thấy con số gì, qua đâu, lúc nào | đoạn | |
| 8 Giao diện | `cam_giac` | Cảm giác mong muốn | đoạn | |
| | `tham_chieu` | App hoặc trang bạn thích | đoạn | |
| 9 Ràng buộc | `han` | Hạn cần có bản dùng được | chữ | |
| | `ngan_sach` | Ngân sách | chữ | |
| | `nguoi_trong` | Ai trông hệ thống sau khi bàn giao | chữ | |
| | `rang_buoc` | Điều không được làm, bảo mật, pháp lý | đoạn | |
| 10 Kèm theo | `tai_lieu` | Tài liệu, link, file | đoạn | |
| | `ghi_chu` | Điều khác Claude nên biết | đoạn | |

Lựa chọn có dấu phẩy bên trong là một lựa chọn: "Dashboard, báo cáo", "Web, landing page", "Bot, automation", "Đọc chứng từ, ảnh".

## Kiểm chất lượng từng mục cần có

Có chữ chưa phải là đủ. Một mục đạt khi:

| Mục | Đạt khi | Chưa đạt, hỏi lại |
|---|---|---|
| Mô tả | Nói được ai làm việc gì nhờ app | Chỉ có tên công nghệ hoặc khẩu hiệu |
| Đang đau ở đâu | Có một tình huống cụ thể và hậu quả, lý tưởng là có con số | Chỉ nói cần quản lý tốt hơn |
| Thế nào là thành công | Có thứ đo được và mốc thời gian | Chỉ nói chạy ổn, dễ dùng |
| Ai dùng | Có vai và số lượng | Chỉ nói nhân viên |
| Ba việc chính | Viết theo trình tự hành động | Danh sách tính năng |

Con số chưa có thì ghi là ước chừng, và đánh dấu là giả định cần kiểm.

## Mục nào chặn việc ở mức nào

| Mức độ | Phải có trước khi làm | Có thể giả định rồi làm |
|---|---|---|
| Thử ý tưởng nhanh | Tên, loại, mô tả, ba việc chính | Mọi thứ khác |
| Bản dùng thật nội bộ | Cả 8 mục cần có, cộng dữ liệu nằm ở đâu, kênh, người trông hệ thống | Giao diện, tham chiếu, ngân sách chi tiết |
| Sản phẩm bán nhiều khách | Như trên, cộng ràng buộc pháp lý, ngân sách, hạn | Tham chiếu giao diện |

## Dấu hiệu cần hỏi thêm dù phiếu đã đủ

- Kênh có Zalo cá nhân: hỏi đã biết rủi ro khóa tài khoản chưa, có tài khoản phụ không.
- Có gửi tin cho khách: hỏi về sự đồng ý nhận tin.
- Có AI trả lời khách: hỏi khâu nào người duyệt.
- Có giọng nói: hỏi kiểu nào trong bốn kiểu ở `voice.md` của skill build app.
- Không có người trông hệ thống: hỏi ai sẽ nhận cảnh báo khi hệ thống lỗi.
- Dữ liệu ghi Chưa có gì: hỏi dữ liệu khách và sản phẩm ban đầu lấy từ đâu.
- Hạn dưới 2 tuần với mức dùng thật: nêu rõ phải cắt phạm vi, hỏi ưu tiên.
