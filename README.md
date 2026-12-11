# Sakura IELTS

App tự học IELTS 4 kỹ năng, giao diện Giáng sinh, chạy ngay trên trình duyệt, không cần đăng nhập.

**Mở app:** https://hungho2507.github.io/sakura-ielts/

## Có gì trong app

- **6 mức band:** 5.0→5.5, 5.5→6.0, 6.0→6.5, 6.5→7.0, 7.0→7.5, 7.5→8.0.
- **Nghe:** chép chính tả theo từng mức, luyện nghe số và đánh vần (bài không bao giờ hết), đề Part 1–4; mục **TED-Ed** với 48 video chính chủ chia theo chủ đề và toàn bộ kênh TED-Ed.
- **Nói:** đọc to với chữ chạy (tốc độ 1–10), 240 câu hỏi Speaking Part 1–3.
- **Đọc:** bản tin tiếng Anh dễ đọc, truyện ngắn, đề IELTS Reading, link 50 bài mới nhất của Breaking News English.
- **Viết:** dịch Việt → Anh (52 chủ đề), viết đoạn 5 câu theo khung IELTS, đề Task 1 & Task 2, bộ công thức Writing.
- **Từ vựng:** 54 chủ đề, câu ví dụ thực tế, tự đặt câu.
- **Tra từ ở mọi nơi:** bôi đen chữ hoặc bật kính lúp rồi chạm vào từ; lưu vào Sổ từ.
- **Giọng đọc thu sẵn chất lượng cao:** gần 1.500 đoạn (bài nghe, câu hỏi Speaking, bài đọc, đoạn văn mẫu, từ vựng, câu ví dụ) được thu sẵn bằng giọng AI tự nhiên: nữ Mỹ ấm áp làm giọng chính, hội thoại có thêm nữ Anh và nam Mỹ. Máy nào nghe cũng giống nhau. Chữ tự dán vào thì đọc bằng giọng của máy theo kiểu kể chuyện. Có nút Dừng đọc.

Tiến độ được lưu trên trình duyệt của mỗi người.

## Cấu trúc

- `index.html`: toàn bộ giao diện và logic.
- `vocab.json`, `translate.json`, `speaking.json`, `listening.json`, `reading.json`, `writing.json`: ngân hàng bài học.
- `feed.json`: bản tin và danh sách Breaking News English.
- `nums.json`: 144 câu luyện nghe số và đánh vần.
- `audio/`: bản thu MP3 và `audio/index.json` (mục lục). Tên file là mã băm của giọng + câu chữ, nên đổi chữ trong bài thì cần thu lại câu đó.

Giọng đọc được tạo bằng mô hình Kokoro-82M (giấy phép Apache 2.0).

## Bài mới mỗi ngày

- Mỗi bài mới là một bản tin trong `feed.json` (bài mới nhất đứng đầu) và có thể ghi giọng đọc riêng bằng trường `"voice"`: tên vai trong `audio/index.json` (`buttery`, `airy`…) hoặc mã giọng Kokoro, ví dụ `bm_george` (nam Anh), `bf_emma` (nữ Anh), `am_michael` (nam Mỹ), `af_heart` (nữ Mỹ). Chữ đầu `a` là giọng Mỹ, `b` là giọng Anh; chữ thứ hai `f` là nữ, `m` là nam. Kokoro chưa có giọng Úc.
- Bài có giọng riêng hiện nhãn "Giọng Anh, nam"…; từ vựng trong bài cũng đọc bằng giọng đó. Máy không có bản thu thì đọc bằng giọng của trình duyệt cùng vùng (Anh hoặc Mỹ), trừ khi người học đã tự chọn giọng.
- Từ vựng của bài được thêm vào chủ đề phù hợp trong `vocab.json`.
- `tools/add_lesson.py` nhận một file bài trong `tools/lessons/` rồi tự thêm bài, thêm từ và thu giọng (Kokoro bản ONNX).

Bài đọc, đề và bản tin đều là nội dung tự soạn. App chỉ lưu tiêu đề và link của Breaking News English, không chép bài gốc.
