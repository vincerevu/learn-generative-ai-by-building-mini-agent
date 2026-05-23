# Bài tập Lesson 07

## Exercise 1 — Thêm tham số cho hàm giả lập
Trong file `src/experiments/07_tool_calling.py`, hàm `get_weather` hiện tại chỉ nhận vào `location`. 
Hãy thử sửa hàm này để nhận thêm tham số `unit` (đơn vị nhiệt độ: "celsius" hoặc "fahrenheit").
1. Cập nhật code hàm `get_weather`.
2. Cập nhật `tools_schema` để báo cho LLM biết về tham số `unit` này (nó là kiểu string, và bạn có thể dùng `enum: ["celsius", "fahrenheit"]`).
3. Chạy lại script và hỏi LLM: "Thời tiết Hà Nội hôm nay tính theo độ F là bao nhiêu?".
Quan sát LLM nhả JSON có chứa `unit="fahrenheit"`.

## Exercise 2 — Phân tích lỗi (Error Analysis)
Điều gì sẽ xảy ra nếu LLM gọi tên một hàm không tồn tại (Ví dụ nó nhả JSON gọi hàm `get_time()` thay vì `get_weather`)?
Trong file thực nghiệm, hiện tại chúng ta đang kiểm tra `tool_call.function.name == "get_weather"`. 
Nếu nó không bằng, chương trình làm gì? Hãy thử viết thêm 1 đoạn code `else` để báo lỗi và mớm lỗi đó lại cho LLM (Ví dụ gửi lại message: `"Lỗi: Hàm get_time không tồn tại."`).

## Exercise 3 — Khám phá Multi-Tool Calling
Một LLM có thể gọi nhiều hàm CÙNG LÚC. Hãy thử thay đổi prompt thành: "Thời tiết ở Hà Nội và Hồ Chí Minh hôm nay thế nào?".
Quan sát biến `response.tool_calls`. Bạn sẽ thấy nó là một mảng (Array) chứa tới 2 tool calls.
(Ở bài học này chúng ta chỉ handle 1 tool call đầu tiên `tool_calls[0]`, nhưng ở bài Agent Loop chúng ta sẽ handle toàn bộ).
