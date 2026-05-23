# Bài tập Lesson 08

## Exercise 1 — Tool Phức Tạp Hơn
Trong file `src/experiments/08_agent_loop.py`, hãy thêm một tool thứ 3 tên là `calculate(expression: str)`.
1. Viết hàm Python nhận vào một biểu thức toán học (ví dụ: `"100 * 24"`) và trả về kết quả dùng hàm `eval()` của Python. (Lưu ý: `eval` khá nguy hiểm trong thực tế, nhưng dùng cho bài tập thì ổn).
2. Thêm khai báo JSON schema cho tool `calculate`.
3. Sửa `user_prompt` thành: *"Thời tiết ở Hà Nội hôm nay thế nào? Và nếu tôi mua 100 cổ phiếu Apple thì tốn bao nhiêu tiền?"*
4. Quan sát vòng lặp: LLM sẽ phải gọi `get_stock_price("AAPL")`, sau đó mới gọi tiếp `calculate("100 * <giá_AAPL>")`. Đây là Sequential Tool Calling!

## Exercise 2 — Giới hạn vòng lặp (Max Iterations)
Vòng lặp `while True` hiện tại có một rủi ro: Nếu LLM bị "ngáo" và liên tục gọi đi gọi lại một tool mà không chịu dừng, code của bạn sẽ chạy vô tận (Infinite Loop) và đốt sạch tiền API.
Hãy thêm một biến đếm `iteration = 0` và giới hạn vòng lặp chỉ được chạy tối đa `MAX_ITERATIONS = 5`. Nếu vượt quá, dùng lệnh `break` và in ra cảnh báo "Vượt quá số lần lặp cho phép".

## Exercise 3 — Quản lý lỗi tự động
Nếu tool bị lỗi (ví dụ hàm `get_stock_price` raise Exception vì tham số sai), chương trình hiện tại sẽ crash.
Hãy thêm khối `try...except` bao quanh dòng `function_result = func_to_call(**func_args)`.
Nếu có lỗi xảy ra, thay vì crash chương trình, hãy biến `function_result = f"Error: {str(e)}"`. Sau đó gửi lại kết quả lỗi này cho LLM.
LLM sẽ tự đọc lỗi và *có thể* tự quyết định gọi lại hàm với tham số đúng đắn hơn! (Đây là khả năng tự sửa lỗi cực kỳ bá đạo của Agent).
