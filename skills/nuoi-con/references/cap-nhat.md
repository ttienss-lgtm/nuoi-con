# Cập nhật: thông tin mới vào đâu

Dành cho người biên soạn. Mỗi kiến thức chỉ có **một nhà**, nơi khác chỉ dẫn tới.

Hỏi lần lượt, dừng ở câu "có" đầu tiên:

1. Là dấu hiệu phải đi viện ngay? → danh sách trong `SKILL.md` của skill mẹ.
2. Chỉ đúng với một nước? → `cac-nuoc.md`.
3. Chỉ đúng với con trai hoặc con gái? → `trai-gai.md`.
4. Là cách làm một việc? → skill con của việc đó: theo tuổi thì `theo-tuoi.md`, xử lý một chuyện cụ thể thì `tinh-huong.md`.
5. Là việc của một tuần, tháng cụ thể? → thẻ tuổi, ghi ngắn.

| Ví dụ | Đi đâu |
|---|---|
| Bài báo về nhạc cho trẻ 6 tháng | `nuoi-con-ngon-ngu`, `theo-tuoi.md` |
| Một trò chơi mới | `nuoi-con-giac-quan-choi`, `tro-choi.md` |
| Lịch tiêm mới của Bộ Y tế | `nuoi-con-suc-khoe`, `theo-tuoi.md` |
| Lịch khám thai, tiêm cho mẹ bầu | `nuoi-con-thai-ky`, `kham-va-song.md` |
| Mẹo dỗ ăn vạ | `nuoi-con-cam-xuc-ky-luat`, `tinh-huong.md` |
| Cách nói với bà nội | `nuoi-con-cha-me`, `nguoi-xung-quanh.md` |
| Món đồ bị cảnh báo nguy hiểm | `nuoi-con-moi-truong`, `theo-tuoi.md` |

**Nhãn chắc chắn:** [A] hướng dẫn y tế hoặc tổng hợp nhiều nghiên cứu; [B] một nghiên cứu tốt; [C] ý kiến chuyên gia hoặc tổng hợp của người soạn; [V] thực hành văn hóa. Dòng về an toàn và sức khỏe chỉ nhận [A].

**Ngoại lệ của "một nhà":** mục "Khi không mở được tệp" trong `SKILL.md` của skill mẹ là bản rút gọn của thẻ tuần và sơ cứu hóc. Sửa bản gốc thì sửa cả ở đó.

**Sau khi sửa:** chạy câu thử của skill đó và câu khẩn của skill mẹ, ghi `CHANGELOG.md`, tăng phiên bản, chạy `python3 scripts/kiem.py`, rồi `python3 scripts/gop-goi.py` và `python3 scripts/gop-moi-ai.py` để đóng gói lại.

**Rà soát:** tiêm chủng, sàng lọc trước sinh và chế độ bảo hiểm mỗi 6 tháng (lần tới 06/2027), phần còn lại mỗi năm (12/2027).
