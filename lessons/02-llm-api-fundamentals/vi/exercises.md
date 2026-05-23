# Bài tập Lesson 02

## Exercise 1 — Tạo `ask_llm()`
Tạo helper function:
```python
def ask_llm(user_message: str) -> str:
    ...
```
Function này dùng `OpenAIClient` bên trong và chỉ trả về text (string) thay vì object `LLMResponse`.

## Exercise 2 — Thêm metadata logging
Sửa đổi ứng dụng của bạn để in ra console các thông tin sau:
- model
- latency_ms
- input_tokens (prompt_tokens)
- output_tokens (completion_tokens)
- total_tokens

## Exercise 3 — Tạo file log JSONL
Mỗi lần gọi LLM, tự động lưu một dòng (dạng JSON) vào file: `examples/outputs/llm_calls.jsonl`

Format mẫu:
```json
{
  "user_message": "Explain LLM simply",
  "model": "gpt-4o-mini",
  "latency_ms": 1200,
  "usage": {
    "prompt_tokens": 20,
    "completion_tokens": 100,
    "total_tokens": 120
  },
  "answer": "..."
}
```

## Exercise 4 — CLI loop
Cập nhật `src/main.py` để dùng vòng lặp `while True`, cho phép user hỏi nhiều câu liên tục:
```text
Ask: ...
Assistant: ...

Ask: ...
Assistant: ...

Ask: exit
Goodbye!
```
*Lưu ý:* Ở bài này chưa cần memory, mỗi câu hỏi gửi lên LLM vẫn hoàn toàn độc lập với các câu trước đó.

## Exercise 5 — Error-friendly CLI
Thêm `try...except` block trong `src/main.py`.
Nếu thiếu API key hoặc gọi API bị lỗi, thay vì crash app với cái stack trace dài ngoằng, hãy in một message dễ hiểu.
Ví dụ:
```text
Could not call LLM API. Please check your API key or network connection.
```
