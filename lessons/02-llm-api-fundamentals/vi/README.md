# Lesson 01: Gọi LLM API đầu tiên

## Mục tiêu
Sau bài này bạn sẽ:
- Hiểu cách thức giao tiếp với một LLM thông qua API.
- Nắm được khái niệm về `message roles` (system, user, assistant).
- Hiểu các tham số quan trọng: `token` và `temperature`.
- Gọi thành công API bằng LangChain để nhận phản hồi từ AI.

## Concept
1. **API (Application Programming Interface)**: Cửa sổ giao tiếp để code của bạn trò chuyện với model AI đang chạy trên cloud (hoặc local).
2. **Message Roles**:
   - `system`: Đóng vai trò cài đặt ngữ cảnh, tính cách, hoặc quy tắc cho AI.
   - `user`: Câu hỏi hoặc yêu cầu từ bạn.
   - `assistant`: Câu trả lời của AI.
3. **Token**: Đơn vị chia nhỏ của văn bản mà LLM hiểu được (không nhất thiết là một từ, có thể là âm tiết hoặc ký tự). Phí API thường tính theo Token.
4. **Temperature**: Thông số điều chỉnh độ "sáng tạo" của AI.
   - `0.0`: Cực kỳ nhất quán và logic, ít ảo giác (tốt cho coding, logic).
   - `0.7 - 1.0`: Sáng tạo, đa dạng (tốt cho viết lách, kể chuyện).

## Mental model
`User Input` -> `Message List [System, User]` -> `LLM API` -> `Assistant Message`

## Code

Chúng ta sẽ viết code sử dụng LangChain vì nó giúp chuẩn hóa giao tiếp với các LLM.

Tạo file `01_basic_llm.py` ở thư mục gốc của project:

```python
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_openai import ChatOpenAI
from src.config import settings

# 1. Khởi tạo model từ config
llm = ChatOpenAI(
    api_key=settings.openai_api_key or "not-needed",
    base_url=settings.openai_base_url,
    model=settings.openai_model,
    temperature=0.7 # Độ sáng tạo
)

# 2. Chuẩn bị danh sách tin nhắn
messages = [
    SystemMessage(content="Bạn là một giáo viên AI thân thiện. Hãy giải thích các khái niệm phức tạp một cách đơn giản nhất."),
    HumanMessage(content="LLM là gì?")
]

# 3. Gọi API và in kết quả
print(f"Đang gửi câu hỏi tới {settings.openai_model}...")
response = llm.invoke(messages)

print("\n--- KẾT QUẢ ---")
print(response.content)
```

## Common bugs
- Lỗi `AuthenticationError`: Sai API Key. Kiểm tra lại `.env`.
- Lỗi `ConnectionError`: Nếu bạn cấu hình `OPENAI_BASE_URL` trỏ về local nhưng quên bật server (Ollama/LM Studio).

## Checkpoint
- Bạn đã tạo thành công file `01_basic_llm.py`.
- Chạy `python 01_basic_llm.py` và AI trả lời thành công.
- Output hiển thị trên terminal một cách rõ ràng.

## Next lesson
Lesson 02: Prompt Engineering cơ bản.
