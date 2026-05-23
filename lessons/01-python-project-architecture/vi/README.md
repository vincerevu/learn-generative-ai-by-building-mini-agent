# Lesson 01: Python Project Architecture for LLM Apps

## Learning Goals
- Cấu trúc một dự án Python gọn gàng, chuẩn production.
- Thiết lập hệ thống cấu hình (Config) qua biến môi trường (.env) bằng Pydantic.
- Cài đặt hệ thống Logging để theo dõi ứng dụng thay vì dùng `print()`.
- Sử dụng Type Hinting chuẩn của Python.
- Cách tổ chức package (module, file `__init__.py`).

## Why This Matters
Nhiều người mới học LLM thường viết toàn bộ code vào một file Jupyter Notebook hoặc một file `app.py` khổng lồ. 
Điều này ổn khi làm demo, nhưng khi build một "AI Agent" thực sự với nhiều tool, bộ nhớ (memory) và RAG, việc không có kiến trúc ngay từ đầu sẽ khiến project rối rắm và khó mở rộng.
"Một kiến trúc tốt giúp code dễ đọc, dễ test và dễ bảo trì."

## Mental Model
`App Entry (main.py)` -> `Config Module (config.py)` + `Logging Module (logger.py)` -> `Core Logic (Agent, RAG, Tools)`

## Core Concepts
1. **Config Management**: Đọc biến môi trường an toàn thay vì hardcode. (Ta dùng `pydantic-settings`).
2. **Logging**: Theo dõi tiến trình thay vì in ra màn hình. Giúp dễ dàng trace bug (truy vết lỗi) trên server.
3. **Typing**: Giúp IDE (như VS Code) gợi ý code và cảnh báo lỗi trước khi chạy code.

## What We Will Build
Chúng ta đã (và sẽ) xây dựng:
1. `src/config.py`: File cấu hình dự án.
2. `src/logger.py`: Module quản lý Log chung.
3. `src/main.py`: File khởi chạy chính.
4. `__init__.py`: Các file trống để báo cho Python biết thư mục này là một module.

## Step-by-Step Implementation

### 1. The `logger.py` module
Tạo file `src/logger.py` với nội dung cơ bản:

```python
import logging
import sys

def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        console_handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
    return logger
```

### 2. Typing in `main.py`
Sửa lại file `src/main.py` của bạn để có Type Hints và dùng Logger:

```python
from src.config import settings
from src.logger import get_logger

# Lấy logger cho file hiện tại
logger = get_logger(__name__)

def run_agent() -> None:
    """Main entry point for the Mini Agent."""
    logger.info("Initializing Mini AI Agent...")
    logger.info(f"Using LLM Model: {settings.openai_model}")
    
    # Logic của AI Agent sẽ nằm ở đây
    logger.info("Agent is ready!")

if __name__ == "__main__":
    run_agent()
```

## How to Test This
Mở terminal và chạy:
```bash
python -m src.main
```
Bạn sẽ thấy output được in ra với format của logger: `Thời gian - src.main - INFO - Initializing Mini AI Agent...` thay vì chỉ in ra dòng chữ bằng `print()`.

## Common Failure Cases
- **ModuleNotFoundError**: Do bạn gọi `python src/main.py` từ bên ngoài thư mục gốc và Python không hiểu `src` là một package. Hãy gọi `python -m src.main` từ root folder.

## Production Notes
Trong thực tế (production), log không chỉ in ra màn hình mà còn lưu vào file, hoặc đẩy lên các dịch vụ như Datadog, Sentry, AWS CloudWatch để theo dõi health của LLM App.

## Checkpoint
- Bạn hiểu tại sao không nên dùng `print()` trong code production.
- Bạn hiểu cách `src/config.py` làm cầu nối với file `.env`.
- Project của bạn đã sẵn sàng và "sạch sẽ" để chuẩn bị tích hợp LLM.

## Next Lesson
Lesson 02: LLM API Fundamentals.
