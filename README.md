# nuoi-con

Bộ skill nuôi dạy con cho cha mẹ Việt, từ lúc mang thai đến 18 tuổi: 1 skill mẹ, 10 skill con, 10 thẻ thai kỳ, 41 thẻ tuổi, kho trò chơi.

**Tác giả:** [Nguyễn Ngọc Tiên Tiến](https://tientien.me), Founder [PEACH Consulting](https://peach.vn/) & [AAU Academy](https://aau.vn/). Tìm hiểu thêm về tác giả: **[tientien.me](https://tientien.me)**

## Nội dung lấy từ đâu

Danh mục **[NGUON.md](NGUON.md)** ghi 113 nguồn kèm tác giả, tên tài liệu, năm và link. Mỗi nguồn được xếp hạng và ghi rõ đã đọc trang hay mới đọc phần tóm tắt.

- **Y tế và an toàn:** WHO, Bộ Y tế, Bệnh viện Nhi Đồng 1, Bệnh viện Nhi Trung ương, Bệnh viện Từ Dũ, Viện Hàn lâm Nhi khoa Hoa Kỳ (AAP), CDC, NHS.
- **Nuôi dạy, chơi, học:** các tổng hợp nhiều nghiên cứu và nghiên cứu có bình duyệt.
- **Phần chưa đủ nguồn** được liệt kê công khai ở cuối danh mục, để bạn biết chỗ nào chỉ là gợi ý.
- **Chưa có bác sĩ nhi hay bác sĩ sản thẩm định.** Nếu bạn là bác sĩ và muốn góp ý, xin mở một Issue.

## Dùng với AI nào cũng được

| Bạn dùng | Cách làm |
|---|---|
| Claude, bản plugin (đủ 11 skill) | Customize > Plugins > Add > Add marketplace, nhập `ttienss-lgtm/nuoi-con`, rồi cài `nuoi-con` |
| Claude, bản một tệp cài | Xem mục "Cài trong 3 phút" bên dưới |
| ChatGPT, Gemini và AI khác đọc được tệp đính kèm | Tải **[nuoi-con-mot-tep.md](https://github.com/ttienss-lgtm/nuoi-con/raw/main/tai-ve/nuoi-con-mot-tep.md)**, đính kèm vào khung chat, nhắn "Làm theo tệp này", rồi hỏi |
| AI không nhận tệp | Dán nội dung **[cau-lenh.txt](https://github.com/ttienss-lgtm/nuoi-con/raw/main/tai-ve/cau-lenh.txt)** vào đầu cuộc trò chuyện (bản này chỉ có quy tắc an toàn và cách trả lời) |

Chỉ cài một bản trên Claude, đừng cài cả plugin lẫn tệp. Đã thử vài câu trên Claude, Gemini và ChatGPT ngày 22/12/2026. AI vẫn có thể trả lời sai, nên hãy mở link nguồn khi việc quan trọng.

## Cài trong 3 phút (ứng dụng Claude)

1. Tải tệp: **[nuoi-con.zip](https://github.com/ttienss-lgtm/nuoi-con/raw/main/tai-ve/nuoi-con.zip)**. Không giải nén.
2. Mở Claude trên máy tính (claude.ai). Vào **Settings > Capabilities**, bật **Code execution and file creation**.
3. Vào **Customize > Skills**, bấm **+**, chọn **Create skill**, rồi **Upload a skill**, chọn tệp vừa tải.

Tên nút có thể đổi theo bản cập nhật; hướng dẫn chính thức: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

**Rồi nhắn như bình thường:**
- "Vợ mình bầu 20 tuần, tuần này mình làm gì?"
- "Con mình sinh ngày 13/12, tuần này mình là cha thì làm gì?"
- "Bé 5 tuần khóc hoài buổi tối"
- "Viết cho ông bà một trang về cách chăm cháu 2 tháng"
- "Làm trò chơi tập đếm cho con 4 tuổi thích xe lửa"

**Mẹo:** tạo một Project riêng cho con và lưu hồ sơ bé trong đó, vì skill không tự nhớ giữa các cuộc trò chuyện. Nhắn "cho mình mẫu hồ sơ bé" để lấy mẫu.

> **Quan trọng:** đây là tài liệu tham khảo, không thay bác sĩ, và chưa được bác sĩ thẩm định. Đang mang thai mà ra máu, ra nước, đau bụng dữ dội, đau đầu mờ mắt, hoặc thai đạp ít đi thì đi viện ngay. Bé dưới 3 tháng sốt từ 38°C (dưới 28 ngày: từ 37,5°C), khó thở, tím tái, co giật, lơ mơ hoặc bỏ bú thì đi viện ngay hoặc gọi **115**, đừng chờ hỏi AI.

**Claude Code:** `/plugin install nuoi-con --marketplace ttienss-lgtm/nuoi-con`

## Bên trong có gì

| Skill | Lo việc |
|---|---|
| `nuoi-con` | Xét an toàn, hồ sơ bé, thẻ tuổi, trai gái, 12 nước, chọn skill con |
| `nuoi-con-thai-ky` | Chuẩn bị có thai, khám thai, ăn uống, dấu hiệu nguy hiểm, đi sinh |
| `nuoi-con-suc-khoe` | Ốm, tai nạn đã xảy ra, tiêm, khám, dậy thì |
| `nuoi-con-an-uong` | Bú, ăn dặm, biếng ăn, răng |
| `nuoi-con-ngu-nghi` | Ngủ an toàn, nếp ngủ, khóc |
| `nuoi-con-giac-quan-choi` | Giác quan, vận động, kho trò chơi, làm game |
| `nuoi-con-ngon-ngu` | Nói, đọc sách, âm nhạc |
| `nuoi-con-cam-xuc-ky-luat` | Ăn vạ, giới hạn, tuổi teen |
| `nuoi-con-cha-me` | Cha, mẹ, ông bà, người giữ trẻ |
| `nuoi-con-moi-truong` | Nhà cửa, đồ vật, phòng tai nạn |
| `nuoi-con-hoc-tap` | Học, học thêm, điện thoại, tiền |

## Dành cho người đóng góp

Báo lỗi hoặc góp ý: mở một Issue, kèm nguồn nếu là nội dung y tế.

**Cập nhật:** đọc `skills/nuoi-con/references/cap-nhat.md` để biết ghi vào đâu.
**Kiểm:** `python3 scripts/kiem.py`. **Đóng gói:** `python3 scripts/gop-goi.py && python3 scripts/gop-moi-ai.py`.
Không đưa thông tin thật của bé vào repo hoặc Issue. Thêm hoặc sửa nguồn ở `skills/nuoi-con/references/nguon.md`, rồi chép sang `NGUON.md`.

## Giấy phép

© 2026 [Nguyễn Ngọc Tiên Tiến](https://tientien.me), Founder PEACH Consulting & AAU Academy. Phát hành theo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.vi).

Bạn được dùng, chép, sửa, dịch và chia sẻ lại, kể cả cho mục đích kinh doanh, miễn là:

- Ghi nguồn: "Bộ skill Nuôi con của Nguyễn Ngọc Tiên Tiến (tientien.me), github.com/ttienss-lgtm/nuoi-con, giấy phép CC BY 4.0".
- Nói rõ nếu bạn đã sửa nội dung, và không làm người khác hiểu rằng tác giả bảo chứng cho bản sửa.

Tài liệu được cung cấp nguyên trạng, không kèm bảo đảm.
