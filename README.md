# Sakura IELTS

App tự học IELTS 4 kỹ năng, tông hồng, chạy ngay trên trình duyệt, không cần đăng nhập.

**Mở app:** https://hungho2507.github.io/sakura-ielts/

## Có gì trong app

- **6 mức band:** 5.0→5.5, 5.5→6.0, 6.0→6.5, 6.5→7.0, 7.0→7.5, 7.5→8.0.
- **Nghe:** giọng đọc kiểu kể chuyện TED-Ed (chậm rõ, ngừng sau mỗi câu); chép chính tả theo từng mức, luyện nghe số và đánh vần (bài không bao giờ hết), đề Part 1–4; mục **TED-Ed** với 48 video chính chủ chia theo chủ đề và toàn bộ kênh TED-Ed.
- **Nói:** đọc to với chữ chạy (tốc độ 1–10), 240 câu hỏi Speaking Part 1–3.
- **Đọc:** bản tin tiếng Anh dễ đọc, truyện ngắn, đề IELTS Reading, link 50 bài mới nhất của Breaking News English.
- **Viết:** dịch Việt → Anh (52 chủ đề), viết đoạn 5 câu theo khung IELTS, đề Task 1 & Task 2, bộ công thức Writing.
- **Từ vựng:** 54 chủ đề, câu ví dụ thực tế, tự đặt câu.
- **Tra từ ở mọi nơi:** bôi đen chữ hoặc bật kính lúp rồi chạm vào từ; lưu vào Sổ từ.
- **Giọng đọc:** tự chọn giọng tiếng Anh Mỹ tự nhiên nhất trên máy; có nút Dừng đọc.

Tiến độ được lưu trên trình duyệt của mỗi người.

## Cấu trúc

- `index.html`: toàn bộ giao diện và logic.
- `vocab.json`, `translate.json`, `speaking.json`, `listening.json`, `reading.json`, `writing.json`: ngân hàng bài học.
- `feed.json`: bản tin và danh sách Breaking News English.

Bài đọc, đề và bản tin đều là nội dung tự soạn. App chỉ lưu tiêu đề và link của Breaking News English, không chép bài gốc.
