# Bài tập Lesson 03

## Exercise 1 — Top_p vs Temperature
Hãy tạo một hàm `run_top_p_experiment()` trong file `src/experiments/03_generation_params.py`.
- Giữ `temperature=1.0` (cố định).
- Cho vòng lặp `top_p` chạy qua các giá trị: `0.1`, `0.5`, `0.9`.
- Dùng một prompt yêu cầu sự sáng tạo: "Hãy viết 1 câu miêu tả một sinh vật ngoài hành tinh kỳ lạ."
- Quan sát và ghi chép lại sự thay đổi về độ phong phú từ vựng khi `top_p` tăng lên.

## Exercise 2 — Phá vỡ giới hạn Max Tokens
- Gọi API với prompt: "Hãy tóm tắt lịch sử chiến tranh thế giới thứ 2 trong 500 từ."
- Cố tình set `max_tokens=20`.
- Bắt kết quả trả về và kiểm tra biến `finish_reason` trong `response.choices[0]` (bạn sẽ cần update class `LLMResponse` trong `openai_client.py` để lưu thêm trường `finish_reason`).
- Nếu `finish_reason == "length"`, hãy in ra dòng chữ màu đỏ cảnh báo user: `[CẢNH BÁO] Câu trả lời đã bị cắt ngắn do giới hạn max_tokens!`.

## Exercise 3 — Presence Penalty để tránh lặp chủ đề
- Viết prompt: "Kể tên các loại trái cây màu đỏ."
- Chạy lần 1 với `presence_penalty=0.0`. Thường model sẽ liệt kê dưa hấu, táo, dâu tây...
- Chạy lần 2 với `presence_penalty=2.0`.
- Chạy lần 3 với `presence_penalty=-2.0` (khuyến khích model lặp lại chủ đề cũ). Quan sát xem văn bản có bị lặp lại những từ nó đã dùng hay không.

## Exercise 4 — Sử dụng Stop Sequence làm Guardrail
Hãy tưởng tượng bạn đang parse dữ liệu theo dòng.
- Viết prompt: "Dịch các từ sau sang tiếng Việt: 1. Apple 2. Banana 3. Cat 4. Dog"
- Nhưng bạn chỉ muốn lấy kết quả cho đúng 2 từ đầu tiên để tiết kiệm tiền.
- Đặt `stop=["3."]` hoặc `stop=["3. Cat"]` để cắt ngang model ngay trước khi nó bắt đầu dịch từ thứ 3.
