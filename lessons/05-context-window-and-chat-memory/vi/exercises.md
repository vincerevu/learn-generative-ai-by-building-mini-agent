# Bài tập Lesson 05

## Exercise 1 — Kiểm tra giới hạn của Sliding Window
Trong file `src/agent/memory.py`, chúng ta đã thiết lập `max_messages = 10`.
Hãy thử chat với `main.py` như sau:
1. "Mật khẩu bí mật của tôi là 'HoaHồngXanh'."
2. Chat liên tục 10 câu vô nghĩa (ví dụ: "Chào", "Hi", "Hello"...).
3. Hỏi lại: "Mật khẩu bí mật của tôi là gì?".
Quan sát xem model có trả lời được không. Tại sao?

## Exercise 2 — Thay đổi kích thước Window
Thử thay đổi tham số `max_messages = 4` trong file `src/main.py` khi khởi tạo `ChatMemory`.
Sau đó chat với bot và xem hiện tượng "mất trí nhớ" xảy ra nhanh như thế nào.

## Exercise 3 — Token Counter (Nâng cao - Optional)
Thay vì đếm số lượng tin nhắn (`max_messages`), hãy thử dùng thư viện `tiktoken` của OpenAI để đếm số lượng token.
1. Cài đặt `pip install tiktoken`.
2. Sửa hàm `get_messages()` trong `ChatMemory` sao cho nó đếm tổng số lượng token của các tin nhắn (từ dưới lên trên). Nếu tổng số token vượt quá `max_tokens = 500`, nó sẽ cắt bỏ các tin nhắn cũ ở đầu danh sách.
Gợi ý:
```python
import tiktoken
encoding = tiktoken.get_encoding("cl100k_base")
num_tokens = len(encoding.encode(text))
```
