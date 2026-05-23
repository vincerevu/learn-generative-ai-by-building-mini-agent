# Bài tập Lesson 06

## Exercise 1 — Xử lý lỗi JSON (Error Handling)
Mở file `src/experiments/06_structured_output.py`.
Cố tình làm hỏng output của LLM bằng cách thêm dòng này ngay trước khi parse JSON (ngay trên dòng `parsed_data = json.loads(...)`):
```python
json_string = "Đây là kết quả của bạn: \n" + json_string
```
Chạy lại script. Chương trình của bạn có bị crash không?
Hãy bọc đoạn `json.loads` vào trong `try...except json.JSONDecodeError` để in ra một câu báo lỗi thân thiện thay vì để chương trình chết đứng.

## Exercise 2 — Tự viết Prompt ép JSON
Trong script thực nghiệm, hãy sửa lại prompt để yêu cầu bóc tách thêm 1 trường dữ liệu nữa: "sentiment" (Cảm xúc của review: "positive", "negative", "neutral").
Chạy lại script và xem kết quả JSON trả về có thêm key "sentiment" không.

## Exercise 3 — (Tùy chọn nâng cao) Pydantic
Nếu bạn đã quen với Python, hãy thử cài thư viện `pydantic` (`pip install pydantic`).
Viết một model:
```python
from pydantic import BaseModel

class MenuItem(BaseModel):
    dish_name: str
    price: int
    category: str
```
Sau khi `json.loads` xong, hãy truyền dictionary đó vào `MenuItem(**parsed_data)`. Nếu dữ liệu bị thiếu hoặc sai kiểu (vd: price trả về là string thay vì int), Pydantic sẽ báo lỗi. Đây chính là cách các production system ép kiểu dữ liệu!
