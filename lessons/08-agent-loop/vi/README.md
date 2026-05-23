# Lesson 08 — The Agent Loop

## Mục tiêu bài học

Sau Lesson 08, bạn sẽ:
- Hiểu được vòng lặp cốt lõi tạo nên sự tự trị (autonomy) của AI Agent: **The Agent Loop** (hay vòng lặp ReAct - Reason & Act).
- Tự động hóa quá trình Tool Calling mà chúng ta đã làm bằng tay ở Lesson 07.
- Xử lý kịch bản Multi-Tool Calling: LLM cần gọi nhiều tool liên tiếp để trả lời một câu hỏi phức tạp.

---

## 1. Hạn chế của Lesson 07

Ở bài trước, chúng ta đã hard-code luồng hoạt động thành đường thẳng (Linear):
`User Hỏi -> LLM gọi 1 hàm -> Code chạy 1 hàm -> LLM tổng hợp -> Kết thúc`

Nhưng thực tế phức tạp hơn nhiều. Giả sử user hỏi: *"Hãy kiểm tra thời tiết ở Hà Nội hôm nay. Nếu trời nắng, hãy gửi email rủ Nam đi uống bia."*

LLM sẽ phải làm gì?
1. Quyết định gọi hàm `get_weather("Hanoi")`.
2. Đọc kết quả `get_weather`. Thấy trời nắng.
3. Quyết định gọi tiếp hàm `send_email(to="Nam", subject="Uống bia", body="...")`.
4. Đọc kết quả `send_email`. Báo cáo thành công.
5. Tổng hợp lại trả lời user: *"Trời nắng đẹp, tôi đã gửi email cho Nam rồi nhé!"*.

Nếu viết code cứng cho từng bước như bài 07, chúng ta sẽ phải viết vô vàn câu lệnh `if/else`. Đó không phải là AI, đó là lập trình truyền thống. 
Làm thế nào để LLM **tự quyết định** khi nào cần gọi thêm hàm, gọi bao nhiêu hàm, và khi nào thì dừng lại?

---

## 2. Vòng lặp tác tử (The Agent Loop)

Thay vì chạy theo đường thẳng, chúng ta thả LLM vào một vòng lặp `while True`. Vòng lặp này chỉ kết thúc khi LLM tự cảm thấy "Đã đủ thông tin để trả lời user, không cần gọi hàm nữa".

Luồng hoạt động của Agent Loop:
1. Gửi toàn bộ lịch sử chat (kèm Tools) cho LLM.
2. LLM trả về kết quả.
3. **Kiểm tra:**
   - Nếu LLM nhả `tool_calls` $\rightarrow$ Chạy TẤT CẢ các tool đó, lấy kết quả nhét vào lịch sử chat. (Quay lại bước 1).
   - Nếu LLM không nhả `tool_calls` (chỉ trả về text) $\rightarrow$ Vòng lặp kết thúc (`break`). In câu trả lời cho User.

Nhờ vòng lặp này, LLM có thể gọi 1 hàm, 10 hàm, hoặc không gọi hàm nào tùy thuộc vào câu hỏi của user!

---

## 3. What We Will Build

Trong bài này, chúng ta sẽ viết file `src/experiments/08_agent_loop.py` để:
1. Tạo 2 tool giả lập: `get_weather(location)` và `get_stock_price(symbol)`.
2. Viết vòng lặp `while True` tự động kiểm tra `tool_calls`.
3. Cho LLM xử lý một câu hỏi cực khó: *"Thời tiết ở Hà Nội thế nào và giá cổ phiếu của Apple hôm nay bao nhiêu?"* (Buộc LLM phải gọi cả 2 hàm).

---

## 4. Code Implementation

Hãy xem `src/experiments/08_agent_loop.py`.
Chạy thử nghiệm:
```bash
python -m src.experiments.08_agent_loop
```

---

## 5. Checkpoint

- [ ] Hiểu được vì sao phải dùng `while True` thay vì gọi thẳng API 1 lần.
- [ ] Chạy thực nghiệm và xem log in ra: LLM tự động nhận ra cần gọi 2 hàm CÙNG LÚC (Parallel Tool Calling) để lấy đủ thông tin.
- [ ] Thấy được sức mạnh của việc tự động hóa: Dù user hỏi 1 hay 10 thông tin, vòng lặp vẫn tự xử lý được.

---

## 6. Next Lesson

Bài tiếp theo: **Lesson 09 — Building the Mini Agent Architecture**.
Chúng ta đã học đủ các mảnh ghép rải rác: LLM API, Memory, Structured Output, Tools, và Agent Loop. Ở bài 09, chúng ta sẽ **gom tất cả lại** để tạo thành một class `Agent` hoàn chỉnh, gọn gàng, chuẩn phong cách OOP như framework OpenClaw!
