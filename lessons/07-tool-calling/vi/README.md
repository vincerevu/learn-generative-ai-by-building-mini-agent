# Lesson 07 — Tool Calling (Function Calling)

## Mục tiêu bài học

Sau Lesson 07, bạn sẽ:
- Hiểu được khái niệm vĩ đại nhất biến LLM từ một "Chatbot" thành một **AI Agent**: Tool Calling (hay còn gọi là Function Calling).
- Nắm được luồng hoạt động (Lifecycle) của một Tool Call.
- Biết cách khai báo danh sách công cụ (Tools schema) cho OpenAI.
- Tự tay build một Tool đơn giản (`get_weather`) và cho phép LLM tự động gọi nó.

---

## 1. Vấn đề: LLM bị mù thông tin thời gian thực

Nếu bạn hỏi ChatGPT (bản không có internet): "Thời tiết hôm nay ở Hà Nội thế nào?".
Nó sẽ trả lời: *"Tôi là một mô hình ngôn ngữ được huấn luyện tới năm 2023, tôi không có khả năng truy cập thông tin thời gian thực..."*

LLM chỉ là một bộ não chứa kiến thức tĩnh. Để nó làm được việc, nó cần có **"Tay"** và **"Mắt"**. 
- "Mắt" để đọc dữ liệu mới (Tìm kiếm Google, Đọc Database).
- "Tay" để thực hiện hành động (Gửi Email, Xóa File).

Đó chính là lúc **Tool Calling** xuất hiện.

---

## 2. Tool Calling hoạt động như thế nào?

Đừng nhầm tưởng rằng LLM có khả năng tự động chạy code Python của bạn. KHÔNG PHẢI VẬY! LLM không hề chạy code.
Luồng hoạt động thực tế diễn ra như sau:

1. **Khai báo (Declaration):** Bạn đưa cho LLM một danh sách các công cụ (dưới dạng JSON Schema). Ví dụ: *"Tao có một hàm tên là `get_weather`, nó cần tham số `location` (kiểu string)"*.
2. **Quyết định (Decision):** User hỏi "Thời tiết Hà Nội sao?". LLM suy nghĩ: *"À, câu này cần dùng hàm `get_weather` với `location = 'Hanoi'`"*.
3. **LLM nhả JSON (Tool Call):** Thay vì trả lời user bằng văn xuôi, LLM trả về một tin nhắn đặc biệt: `{"name": "get_weather", "arguments": {"location": "Hanoi"}}`.
4. **App của bạn chạy code (Execution):** Code Python của bạn bắt được tin nhắn đó. Nó tự động gọi hàm `get_weather("Hanoi")` của chính bạn. Code trả về kết quả `"Nắng, 32 độ"`.
5. **Báo cáo lại cho LLM (Feedback):** Bạn gửi lại kết quả `"Nắng, 32 độ"` cho LLM.
6. **LLM tổng hợp (Response):** Dựa vào kết quả đó, LLM trả lời user: *"Thời tiết ở Hà Nội hiện tại đang nắng và 32 độ nhé!"*.

Bạn thấy đấy, bản chất của Tool Calling chính là **Structured Output** (Lesson 06) kết hợp với **Logic lập trình của bạn**!

---

## 3. What We Will Build

Trong bài này, chúng ta sẽ viết file `src/experiments/07_tool_calling.py` để:
1. Định nghĩa một hàm Python giả lập: `get_weather(location)`.
2. Định nghĩa schema JSON của hàm đó để giới thiệu cho LLM.
3. Chat với LLM. Xem cách nó tự động chọn gọi hàm `get_weather` khi được hỏi về thời tiết.
4. Chạy hàm Python, lấy kết quả, và mớm lại cho LLM để ra câu trả lời cuối cùng.

---

## 4. Code Implementation

Hãy xem `src/experiments/07_tool_calling.py`.
Chạy thử nghiệm:
```bash
python -m src.experiments.07_tool_calling
```

---

## 5. Checkpoint

- [ ] Hiểu rằng LLM KHÔNG tự chạy code, nó chỉ nhả ra JSON để code CỦA BẠN chạy.
- [ ] Nắm được vòng lặp 6 bước của Tool Calling.
- [ ] Chạy thành công file thực nghiệm và xem cách LLM tổng hợp câu trả lời từ dữ liệu của hàm.

---

## 6. Next Lesson

Bài tiếp theo: **Lesson 08 — The Agent Loop**.
Ở bài 07 này, chúng ta đang viết code cứng (hard-code) để bắt kết quả và gọi hàm 1 lần. Nhưng nếu LLM cần gọi 3 hàm liên tiếp thì sao? Làm sao để tự động hóa hoàn toàn quá trình này? Đó chính là **Agent Loop** (Vòng lặp tác tử) - trái tim của mọi hệ thống AI tự trị!
