# Lesson 09 — Building the Mini Agent Architecture

## Mục tiêu bài học

Sau Lesson 09, bạn sẽ:
- Nắm được cách thiết kế kiến trúc phần mềm hướng đối tượng (OOP) cho một AI Agent.
- Chuyển đổi toàn bộ các file thực nghiệm (experiments) rải rác từ Bài 0-8 thành một module `src/agent/` hoàn chỉnh, gọn gàng và mạnh mẽ.
- Áp dụng pattern `ToolRegistry` để quản lý các công cụ linh hoạt.
- Đưa Agent Loop vào phương thức `run()` của class `Agent`.

---

## 1. Vấn đề của các bài trước

Ở các bài từ 0 đến 8, chúng ta đã học từng khái niệm đơn lẻ (API Client, Memory, Tools, Agent Loop). Tuy nhiên, code của chúng ta là những script chạy tuyến tính rải rác.
Trong thế giới thực (như framework LangChain, LlamaIndex, hay OpenClaw), code không được viết như vậy. Nó phải được module hóa thành các Class để có thể tái sử dụng, mở rộng, và bảo trì.

Hãy tưởng tượng bạn đang chế tạo một con robot thực sự:
- **Bộ não (Brain):** `OpenAIClient` (Kết nối với LLM)
- **Ký ức (Memory):** `ChatMemory` (Nhớ lại đoạn hội thoại)
- **Chân tay (Tools):** `ToolRegistry` (Danh sách các việc có thể làm)
- **Tính cách (Persona):** `SYSTEM_PROMPT`
- **Hệ thần kinh điều khiển (The Loop):** `Agent.run()`

Hôm nay, chúng ta sẽ lắp ráp tất cả những bộ phận đó thành một cỗ máy hoàn chỉnh!

---

## 2. Kiến trúc Mini Agent

Chúng ta sẽ xây dựng cấu trúc thư mục như sau:
```
src/
├── llm/
│   └── openai_client.py   # Lõi gọi API
├── agent/
│   ├── memory.py          # Quản lý lịch sử chat
│   ├── system_prompt.py   # System prompt
│   ├── tools.py           # Class quản lý và đăng ký các tool
│   └── core.py            # Nơi định nghĩa class Agent chứa vòng lặp
└── main.py                # File chạy ứng dụng cuối cùng
```

### Pattern quan trọng: ToolRegistry
Thay vì tạo file JSON lộn xộn cho Tool Schema và một Dictionary rườm rà cho Tool Functions (như bài 08), chúng ta tạo một class `ToolRegistry`. Mỗi khi muốn thêm tool mới, ta chỉ cần gọi `registry.register(name, func, schema)`. Class này sẽ tự động lo việc quản lý và trích xuất danh sách schema cho LLM.

---

## 3. What We Will Build

1. Tạo `src/agent/tools.py` để định nghĩa `Tool` và `ToolRegistry`.
2. Tạo `src/agent/core.py` định nghĩa class `Agent`. Nó sẽ nhận một `OpenAIClient`, khởi tạo `ChatMemory`, nhận vào một list các tools, và chứa phương thức `run(user_prompt)`.
3. Sửa lại `src/main.py`. Giờ đây `main.py` sẽ cực kỳ ngắn gọn, sạch sẽ: Khởi tạo Agent và chạy vòng lặp tương tác với User ở Console.

---

## 4. Code Implementation

Vui lòng xem các file:
- `src/agent/tools.py`
- `src/agent/core.py`
- `src/main.py`

Để chạy Mini Agent hoàn chỉnh:
```bash
python -m src.main
```

---

## 5. Checkpoint

- [ ] Hiểu được vai trò của từng Class trong kiến trúc AI Agent.
- [ ] Thấy được sự thanh lịch của OOP khi đóng gói các logic phức tạp (Memory, Loop, Tools) vào một cấu trúc thống nhất.
- [ ] Chạy thành công ứng dụng `main.py`, chat qua lại với AI và kiểm tra xem nó có giữ được bộ nhớ và gọi tool chuẩn xác hay không.

---

## 6. Next Lesson

Bài tiếp theo: **Lesson 10 — Advanced System Prompts & Guardrails**.
Kiến trúc đã xong! Giờ là lúc chúng ta biến MiniClaw thành một "Chuyên gia thực thụ" bằng cách nhúng các kỹ thuật Prompt Engineering nâng cao (Chain of Thought nội suy, Persona sâu, và Guardrails chống bị Hack/Jailbreak).
