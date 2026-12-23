# Sakura IELTS: quy tắc khi thêm bài mới

Người dùng (chủ app) yêu cầu ngày 13/12/2026. Mọi bài mới, dù thêm tay hay do việc tự động 6h sáng/6h tối thêm, đều phải theo các quy tắc sau.

## 1. Giọng đọc: luôn là giọng số 1, giống các bài cũ
- Mỗi bài mới phải đọc đúng bằng giọng của các bài cũ: **giọng số 1**, vai `"buttery"` (Kokoro `af_heart`, nữ Mỹ ấm áp).
- Ghi `"voice": "buttery"` trong file bài. Không chọn giọng khác, kể cả khi chủ đề là nước Anh hay Úc.
- `tools/add_lesson.py` tự đặt giọng này, tốc độ 0.92 (từ đơn 0.9), ngắt 0.32 giây giữa câu và 0.6 giây giữa đoạn, giống bản thu cũ.

## 2. Từ vựng: mỗi từ phải có cách đặt câu
- Mỗi từ mới trong `"vocab"` phải có **đúng 2 mẫu câu thông dụng nhất** trong trường `"use"` của file bài.
- Mẫu câu là cụm từ hay đi kèm (collocation) hoặc cấu trúc câu người bản xứ hay dùng nhất với từ đó.
- Định dạng giống `usage.json`:
  ```json
  "use": {
    "từ": [
      ["mẫu câu, ví dụ: reduce + N / be + adj + to + V", "giải thích ngắn tiếng Việt", "câu ví dụ tiếng Anh tự nhiên, đời thường, 8–14 từ", "nghĩa tiếng Việt của câu"],
      ["mẫu 2", "…", "…", "…"]
    ]
  }
  ```
- Câu ví dụ là câu đời thường, áp dụng vào thực tế. Không trùng với mẫu đã có trong `usage.json`.
- Thẻ từ vựng trong app hiện 2 mẫu này kèm câu ví dụ có bản thu, rồi cho người học tự đặt câu theo mẫu.

## 3. Cách thêm bài
1. Tạo `tools/lessons/YYYY-MM-DD.json`, theo mẫu `tools/lessons/2026-12-11.json` (các trường `article`, `vocab_topic`, `vocab`, `use`).
2. Chạy `python -I tools/add_lesson.py . tools/lessons/YYYY-MM-DD.json THƯ_MỤC_MÔ_HÌNH`.
   - Cần cài kokoro-onnx, soundfile và ffmpeg.
   - Mô hình là `kokoro-v1.0.onnx` và `voices-v1.0.bin`, trong bản phát hành "model-files-v1.0" của github.com/thewh1teagle/kokoro-onnx.
3. Nếu tool báo "THIẾU mẫu câu", bổ sung `use` rồi chạy lại. Tool bỏ qua phần đã làm.
4. Tool tự làm các việc sau:
   - thêm bài vào `feed.json`
   - thêm từ vào `vocab.json` và mẫu câu vào `usage.json`
   - thu MP3 cho bài, từ, câu ví dụ và câu mẫu vào `audio/`, cập nhật `audio/index.json` (kèm mốc thời gian từng câu để chữ chạy theo giọng)
5. Chỉ thêm, không xóa hay sửa bài cũ.
6. **Hẹn giờ:** mỗi ngày có 2 bài. Đặt tên file `YYYY-MM-DD-sang.json` (6 giờ sáng) và `YYYY-MM-DD-toi.json` (6 giờ tối). Thêm trường `"at"` vào `article`, ví dụ `"at": "2026-12-24T18:00:00+07:00"`. Trang chỉ hiện bài và từ mới của bài từ giờ đó. Không có `"at"` thì bài hiện ngay. Bài đang chờ vẫn nằm công khai trong repo.

## 4. Nội dung
- Viết bài hoàn toàn bằng lời của mình. Không chép hay diễn giải sát câu của nguồn nào, không chép bản ghi TED.
- Breaking News English chỉ lưu tiêu đề và link.
