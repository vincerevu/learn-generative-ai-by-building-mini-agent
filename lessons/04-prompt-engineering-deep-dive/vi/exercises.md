# Bài tập Lesson 04

## Exercise 1 — Cải thiện Bad Prompt
Bạn có một prompt tồi như sau:
> "Viết cho tôi một bài post facebook về khóa học AI mới mở."

Hãy dùng 3 nguyên tắc (Clarity, Specificity, Context) để viết lại prompt này.
Yêu cầu:
- Rõ ràng bối cảnh (Khóa học dành cho ai, giá bao nhiêu).
- Yêu cầu định dạng cụ thể (Có icon, có kêu gọi hành động (Call to Action), dài tối đa 200 từ).
- Thử chạy cả 2 prompt (tồi và tốt) bằng script hoặc qua giao diện để xem sự khác biệt.

## Exercise 2 — Tạo Few-shot prompt cho việc trích xuất thông tin
Hãy viết một prompt để trích xuất "Tên" và "Tuổi" từ một đoạn văn bản. Cung cấp ít nhất 2 ví dụ (shots) ở format JSON.
Ví dụ:
```text
Trích xuất thông tin từ đoạn văn sau thành format JSON.
Ví dụ 1:
Input: "Anh Nguyễn Văn A năm nay 30 tuổi, đang làm kỹ sư."
Output: {"name": "Nguyễn Văn A", "age": 30}

Ví dụ 2:
...
```

## Exercise 3 — Phá vỡ Chain of Thought
Một trong những điểm yếu của LLM là toán học và đếm ký tự.
Hãy thử 2 prompt sau:
- Prompt 1 (Zero-shot): "Từ 'strawberry' có bao nhiêu chữ 'r'?"
- Prompt 2 (Chain of Thought): "Từ 'strawberry' có bao nhiêu chữ 'r'? Hãy suy nghĩ từng bước, đếm từng ký tự một từ trái sang phải trước khi đưa ra kết quả."
Quan sát xem model có trả lời đúng ở Prompt 2 không.

## Exercise 4 — Update `main.py`
Mở file `src/main.py`. Cập nhật `system_message` mặc định đang gọi trong hàm `build_messages()`. Thay vì dùng chuỗi string ngắn, hãy import và truyền vào `SYSTEM_PROMPT` mà chúng ta vừa tạo trong `src/agent/system_prompt.py`. Từ giờ trở đi, ứng dụng CLI của bạn đã chính thức hóa thân thành **MiniClaw**!
