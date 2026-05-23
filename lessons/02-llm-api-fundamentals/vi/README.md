# Lesson 02 — LLM API Fundamentals

## Mục tiêu bài học

Sau Lesson 02, bạn sẽ có thể:

- Gọi được LLM API bằng Python
- Hiểu model là gì
- Hiểu message roles: system, user, assistant
- Hiểu chat completion request/response
- Biết đọc response object
- Biết log input/output
- Biết xử lý lỗi cơ bản
- Hiểu token usage, latency, cost ở mức nền tảng
- Có reusable LLM client cho các lesson sau

Output cuối bài:
```text
User nhập câu hỏi từ terminal
↓
Python gửi messages tới LLM API
↓
LLM trả về response
↓
App in answer + metadata cơ bản
```

---

## 1. Concepts cần có

### 1.1 LLM API là gì?

LLM API là cách chương trình của mình giao tiếp với Large Language Model.
Thay vì chat trên web UI, mình gửi request bằng code.

Flow:
```text
Python App
↓
LLM Provider API
↓
Model
↓
Response
```

### 1.2 Model là gì?

Model là AI engine xử lý request của mình.

Ví dụ config:
```env
OPENAI_MODEL=gpt-4o-mini
```

Cần nói rõ:
- Model khác nhau có chất lượng khác nhau
- Tốc độ khác nhau
- Giá khác nhau
- Context window khác nhau
- Khả năng reasoning/tool/structured output có thể khác nhau

### 1.3 Chat completion là gì?

Chat completion là kiểu API nhận danh sách messages và trả về message tiếp theo của assistant.

Input:
```python
messages = [
    {"role": "system", "content": "You are a helpful AI tutor."},
    {"role": "user", "content": "Explain LLM simply."}
]
```

Output:
```python
assistant_message = response.choices[0].message.content
```

### 1.4 Message roles

| Role        | Ý nghĩa                             | Ví dụ                         |
| ----------- | ----------------------------------- | ----------------------------- |
| `system`    | Đặt luật chơi/hành vi cho assistant | “You are a helpful AI tutor.” |
| `user`      | Tin nhắn từ người dùng              | “Explain RAG.”                |
| `assistant` | Câu trả lời trước đó của AI         | “RAG means…”                  |

Lesson này dùng chủ yếu: `system + user`
Nhưng bạn nên hiểu `assistant` để chuẩn bị cho Chat Memory sau này.

### 1.5 Token là gì?

Token là đơn vị text mà model xử lý. Một từ có thể là một hoặc nhiều token.

Cần hiểu:
- `input tokens` = token trong prompt/messages gửi vào
- `output tokens` = token model sinh ra
- `total tokens` = input + output

Vì token ảnh hưởng đến cost, latency, context window và max output length. Ở Lesson này chỉ cần đọc `usage` nếu provider trả về. 

### 1.6 Latency là gì?

Latency là thời gian từ lúc gửi request đến lúc nhận response.
Cần log: `start_time`, `end_time`, `latency_ms`.
Vì sau này khi build app thật, latency rất quan trọng.

### 1.7 Cost cơ bản

LLM API thường tính tiền theo số token input/output.
Lesson này chưa cần tính cost chính xác, nhưng nên log token usage để chuẩn bị cho observability sau này.

### 1.8 Error handling

Các lỗi cần nhắc:
- Missing API key
- Invalid API key
- Rate limit
- Timeout
- Network error
- Model not found
- Insufficient quota

Cần build wrapper có xử lý lỗi cơ bản, không để crash vô nghĩa.

### 1.9 Tính không lưu trạng thái (Statelessness) ⚠️

LLM API là **Stateless** (không lưu trạng thái). Mỗi request gửi đi là một phiên hoàn toàn độc lập, API không hề lưu lại lịch sử chat của bạn. Để AI "nhớ" câu hỏi trước đó, ta phải chủ động gửi lại toàn bộ lịch sử chat vào danh sách `messages` mỗi lần gọi API.

### 1.10 Streaming vs Blocking

- **Blocking (Đồng bộ):** User phải đợi model sinh xong 100% câu trả lời thì app mới nhận được kết quả (như code trong Lesson này).
- **Streaming:** Trả về từng chữ ngay khi model sinh ra (giống hiệu ứng gõ phím trên ChatGPT). Kỹ thuật này giúp giảm Perceived Latency (độ trễ cảm nhận) cực kỳ hiệu quả.

### 1.11 Instruction-Tuned vs Base Models

Tại sao lại gọi là `chat.completions`? Vì các model ta dùng (như `gpt-4o-mini`) là **Instruction-Tuned Models** — được huấn luyện đặc biệt để đóng vai (roleplay) và tuân thủ `system prompt`. Chúng khác với các **Base Models** ngày xưa vốn chỉ biết dự đoán từ tiếp theo của một đoạn văn bản.

### 1.12 Temperature (Preview)

Tham số điều khiển độ "sáng tạo" của câu trả lời (từ 0.0 đến 1.0). Ở bài này ta tạm để `0.7` cho kết quả tự nhiên. Chúng ta sẽ tìm hiểu cực kỳ sâu về nó ở ngay Lesson 03.

### 1.13 Production Note: Bảo mật API Key

- **KHÔNG BAO GIỜ** in API Key ra terminal hay commit lên GitHub.
- Hãy thiết lập **Usage Limits (Budget limit)** trên dashboard của OpenAI để phòng trường hợp code bị lỗi vòng lặp vô hạn (infinite loop) gây tốn tiền oan.

---

## 2. Code cần build trong Lesson 02

### 2.1 Update `requirements.txt`
Thêm: `openai>=1.0.0` và `rich>=13.0.0`

### 2.2 Update `.env` (copy từ `.env.example`)
```env
APP_NAME=Mini LLM Engineer
APP_ENV=development

OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini
```

### 2.3 Tạo `src/llm/openai_client.py`
Mục tiêu: gom logic gọi OpenAI vào một module riêng (Chi tiết code xem trong file project).
Module này định nghĩa `LLMResponse` dataclass và `OpenAIClient` wrapper xử lý các phần tracking usage và latency.

### 2.4 Update `src/main.py`
Build một ứng dụng CLI cơ bản gọi hàm `chat` từ `OpenAIClient` và sử dụng `rich` để in kết quả có màu cho dễ nhìn.

---

## 3. Flow hoạt động

```text
python -m src.main
↓
User nhập câu hỏi
↓
main.py build messages
↓
OpenAIClient.chat() gửi request
↓
OpenAI API trả response
↓
App parse assistant message
↓
App in answer + metadata
```

---

## 4. Experiments

### Experiment 1 — Đổi system message
Chạy cùng một câu hỏi với 2 system prompt:
- `You are a friendly AI tutor.`
- `You are a strict senior software engineer.`

Quan sát: tone thay đổi không? độ chi tiết thay đổi không? cách giải thích khác không?

### Experiment 2 — Đổi model
Đổi trong `.env`: `OPENAI_MODEL=gpt-4o-mini` thành model khác (nếu dùng API khác hoặc local).
So sánh: latency, chất lượng, độ dài answer.

### Experiment 3 — Log latency
Gọi cùng một prompt 3 lần. Ghi lại: `run_id`, `model`, `latency_ms`, `response_length`.
Mục tiêu: hiểu LLM API có độ trễ thay đổi theo từng request.

### Experiment 4 — Giới hạn `max_tokens`
Thử đổi code `max_tokens=50` và `max_tokens=300`.
Quan sát: output bị ngắn/cắt không? câu trả lời đủ ý không?

---

## 5. Common bugs

### Bug 1 — Missing API key
- Lỗi: `ValueError: Missing OPENAI_API_KEY`
- Cách sửa: Thêm `OPENAI_API_KEY` vào file `.env`.

### Bug 2 — Chưa cài package
- Lỗi: `ModuleNotFoundError: No module named 'openai'`
- Cách sửa: Chạy `pip install -r requirements.txt`.

### Bug 3 — Import lỗi
- Lỗi: `ModuleNotFoundError: No module named 'src'`
- Cách sửa: Chạy code bằng `python -m src.main` từ thư mục gốc dự án.

### Bug 4 — API key sai
- Lỗi: `AuthenticationError`
- Cách sửa: Kiểm tra lại API key trong `.env`.

### Bug 5 — Hết quota / rate limit
- Lỗi: `RateLimitError` hoặc `Insufficient quota`
- Cách sửa: Kiểm tra billing/quota của tài khoản. Đợi rồi retry.

---

## 6. Checkpoint

Trước khi sang lesson tiếp theo, đảm bảo bạn:
- [ ] Giải thích được LLM API là gì
- [ ] Giải thích được model là gì
- [ ] Giải thích được chat completion là gì
- [ ] Hiểu roles: `system`, `user`, và `assistant`
- [ ] Hiểu input/output tokens là gì
- [ ] Hiểu tại sao token usage quan trọng
- [ ] Hiểu latency là gì
- [ ] Thêm được `openai` vào `requirements.txt`
- [ ] Thêm được `OPENAI_API_KEY` và `OPENAI_MODEL` vào `.env`
- [ ] Tạo được `src/llm/openai_client.py`
- [ ] Build được messages với `system` và `user`
- [ ] Gọi thành công LLM API bằng Python
- [ ] Đọc được response object
- [ ] In được metadata như model, latency, và token usage
- [ ] Chạy thành công ứng dụng qua CLI và nhận câu trả lời.

---

## 7. Next Lesson

Sau Lesson 02 sẽ là: **Lesson 03 — Generation Parameters Deep Dive**

Lesson này mới chỉ giới thiệu cơ bản. Bài sau sẽ học sâu về `temperature`, `top_p`, `max_tokens`, `stop sequences`, `frequency_penalty`, v.v...
