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
- `usage.json`: 2 mẫu câu thông dụng cho mỗi từ vựng.
- `dictation.json`: câu thêm cho phần Chép chính tả, khoảng 400 câu mỗi mức (ngoài 12 câu trong `listening.json`), tất cả đã thu bằng giọng số 1. Chỉ thêm câu mới vào cuối danh sách của mỗi mức, không xóa hay đổi thứ tự câu cũ.
- `audio/`: bản thu MP3 và `audio/index.json` (mục lục). Tên file là mã băm của giọng + câu chữ, nên đổi chữ trong bài thì cần thu lại câu đó.

Giọng đọc được tạo bằng mô hình Kokoro-82M (giấy phép Apache 2.0).

## Bài mới mỗi ngày

- Mỗi bài mới là một bản tin trong `feed.json` (bài mới nhất đứng đầu). Bài luôn đọc bằng **giọng số 1** (`"voice": "buttery"`, nữ Mỹ af_heart), giống hệt các bài cũ. Xem `CLAUDE.md`.
- Từ vựng của bài được thêm vào chủ đề phù hợp trong `vocab.json`. Mỗi từ có 2 mẫu câu thông dụng trong `usage.json`.
- `tools/add_lesson.py` nhận một file bài trong `tools/lessons/`, rồi tự thêm bài, thêm từ, thêm mẫu câu và thu giọng (Kokoro bản ONNX).

## Từ vựng: cách đặt câu

- `usage.json`: mỗi từ có 2 mẫu câu người bản xứ hay dùng nhất. Mỗi mẫu gồm: công thức, giải thích tiếng Việt, câu ví dụ đời thường (có bản thu giọng số 1) và nghĩa tiếng Việt.
- Thẻ từ vựng hiện 2 mẫu này, rồi cho người học tự đặt câu theo mẫu. App kiểm tra câu đó (trong Claude thì Claude chấm).

Bài đọc, đề và bản tin đều là nội dung tự soạn. App chỉ lưu tiêu đề và link của Breaking News English, không chép bài gốc.

## Tiến độ học (từ 01/01/2027)
- App dành cho một người học: chủ app.
- Bản trong Claude (https://claude.ai/artifact/C1ja6pLvHaEat5wfg5vv9Q) tự lưu tiến độ của chủ app vào cơ sở dữ liệu, tài liệu `me/progress` (chỉ chủ app đọc và ghi được). Lưu sau mỗi bước, khi ẩn hoặc đóng app, và tự gộp tiến độ giữa các máy.
- Trên website, tiến độ chỉ nằm trong trình duyệt. Thẻ "Giữ tiến độ học" ở trang chủ có nút mở bản trong Claude, tải file sao lưu và khôi phục từ file.
- Tiến độ trước 01/01/2027 đã được nhập lại: Viết → Dịch, 5 chủ đề đầu (đến "Nhà hàng & ăn uống") đã làm, chủ đề tiếp theo là "Du lịch".
