# Lesson 0: Setup môi trường và cấu trúc project

Chào mừng bạn đến với repo **Mini LLM Engineer**.

Đây là một repo học Generative AI / LLM Engineering theo hướng project-based. Thay vì chỉ học lý thuyết rời rạc, chúng ta sẽ vừa học từng khái niệm, vừa build dần một project xuyên suốt: một **Mini Personal AI Agent**.

Sau khi hoàn thành toàn bộ series, agent của chúng ta sẽ có thể:

- Chat với người dùng
- Ghi nhớ lịch sử hội thoại
- Trả lời câu hỏi dựa trên tài liệu bằng RAG
- Gọi tools
- Điều phối workflow bằng LangGraph
- Có skill system đơn giản
- Có API bằng FastAPI
- Có UI bằng Streamlit
- Có long-term memory
- Có phần evaluation/logging cơ bản

Trong Lesson 0, chúng ta chưa gọi LLM API. Mục tiêu của bài này là setup project thật sạch để chuẩn bị cho các lesson sau.

---

## Mục tiêu

Sau bài này, bạn sẽ:

- Hiểu repo này học theo cách nào
- Cài được Python virtual environment
- Cài được dependencies
- Biết cách dùng file `.env` (Bao gồm cấu hình OpenAI tương thích như Local LLM, DeepSeek...)
- Biết vì sao không nên commit API key lên GitHub
- Hiểu cấu trúc thư mục hiện tại
- Chạy được script kiểm tra setup đầu tiên

---

## 1. Prerequisites

Bạn cần cài sẵn:

- Python 3.10+
- Git
- VS Code hoặc Cursor
- Terminal / PowerShell

Bạn nên biết Python cơ bản:

- Biến
- Hàm
- List / dict
- Import module
- Chạy file Python

Bạn chưa cần biết:

- Machine Learning sâu
- Deep Learning
- LangChain
- LangGraph
- RAG
- Vector database
- Docker

Những phần đó sẽ được học dần ở các lesson sau.

---

## 2. Cấu trúc project hiện tại

Project hiện tại có cấu trúc như sau:

```text
learn-generative-ai-by-building-mini-agent/
├── docs/
├── examples/
├── lessons/
│   └── 00-setup/
│       ├── en/
│       └── vi/
├── src/
│   ├── agent/
│   ├── api/
│   ├── llm/
│   ├── memory/
│   ├── rag/
│   ├── skills/
│   ├── tools/
│   ├── ui/
│   └── __init__.py
├── tests/
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt

---

## 3. Cấu hình biến môi trường (.env)

Trong project này, chúng ta sử dụng thư viện `python-dotenv` để load các API Key và cấu hình từ file `.env`. File này sẽ **không bao giờ** được commit lên GitHub để bảo vệ bảo mật cho key của bạn.

1. Copy file mẫu `.env.example` thành file `.env`
   - Windows: `copy .env.example .env`
   - macOS/Linux: `cp .env.example .env`
2. Mở file `.env` và điền cấu hình:

```env
# Mặc định là dùng OpenAI
OPENAI_API_KEY=sk-proj-xxxxxx

# NẾU BẠN DÙNG LOCAL LLM HAY DEEPSEEK/GROQ
# Bạn hoàn toàn có thể trỏ LangChain về các API tương thích chuẩn OpenAI.
# Ví dụ chạy LM Studio ở máy local:
OPENAI_BASE_URL=http://localhost:1234/v1
LLM_MODEL=tên-model-đang-chạy
```

Lưu file lại là xong! Lớp `Settings` trong `src/config.py` sẽ tự động đọc các file này cho bạn sử dụng xuyên suốt tutorial.

---

## 4. Chạy script kiểm tra đầu tiên

Mở terminal ở thư mục gốc (nơi có file `.env`) và chạy lệnh Python đơn giản sau để kiểm tra môi trường:

```bash
python -c "from src.config import settings; print(f'Model: {settings.openai_model}, Base URL: {settings.openai_base_url}')"
```
Nếu in ra đúng kết quả bạn vừa nhập ở file `.env` thì chúc mừng, bạn đã setup thành công **Lesson 00**! Sẵn sàng sang Lesson 01.