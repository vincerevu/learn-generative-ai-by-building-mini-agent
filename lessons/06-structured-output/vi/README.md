# Lesson 06 — Structured Output

## Mục tiêu bài học

Sau Lesson 06, bạn sẽ:
- Hiểu được tại sao Structured Output (Dữ liệu có cấu trúc) lại là xương sống của mọi ứng dụng AI thực tế.
- Biết cách ép LLM trả về đúng định dạng JSON thông qua Prompting và System constraints.
- Nắm được cách bóc tách (Parse) và xử lý lỗi (Error Handling) khi JSON bị hỏng.
- Làm quen với khái niệm `response_format` trong API của OpenAI.

---

## 1. Vấn đề của "Văn xuôi" (Unstructured Text)

Đến hiện tại, MiniClaw của chúng ta là một chatbot trò chuyện. Nhập vào text, trả ra text.
Nhưng hãy tưởng tượng bạn đang build một AI đọc CV xin việc, và bạn cần lấy Tên, Email, Số điện thoại để tự động lưu vào Database.

Nếu LLM trả về: *"Chào bạn, tôi tìm thấy tên anh ấy là John Doe, và email là john@gmail.com nhé."* 
=> **Chương trình của bạn sẽ sập (Crash)**. Code (Python/NodeJS) không biết cách hiểu văn xuôi, nó chỉ hiểu Object, Array, Dictionary.

**Structured Output** (chủ yếu là JSON) là cách chúng ta ép LLM từ một "nhà văn bay bổng" trở thành một "cỗ máy biến đổi dữ liệu chuẩn xác".

---

## 2. Làm thế nào để ép LLM xuất ra JSON?

Có 3 level để giải quyết bài toán này, từ dễ đến khó:

### Level 1: Dùng Prompt (Prompt Engineering)
Chỉ đơn giản là yêu cầu trong Prompt:
> "Chỉ trả về định dạng JSON, không giải thích gì thêm, không bọc trong markdown (```json)."

Kèm theo một vài ví dụ (Few-shot) để model học theo. Đây là cách phổ thông nhất, chạy được trên mọi model từ xịn đến dỏm. Tuy nhiên, thi thoảng model vẫn "ngứa miệng" chào hỏi vài câu dẫn đến lỗi parse JSON.

### Level 2: Dùng `response_format` (API Level)
OpenAI API (và nhiều bên khác) cung cấp một tham số là `response_format={"type": "json_object"}`. 
Khi bật cờ này lên, API sẽ **đảm bảo 100%** output trả về là một JSON hợp lệ (không bị đứt gãy syntax).
*Lưu ý:* Kể cả bật cờ này, bạn VẪN PHẢI nhắc chữ "JSON" trong system prompt, nếu không API có thể trả về lỗi.

### Level 3: Structured Outputs (JSON Schema strict)
Các model đời mới nhất (như `gpt-4o`) hỗ trợ tính năng Structured Outputs hoàn chỉnh. Bạn định nghĩa một Schema (dùng thư viện như Pydantic), truyền vào API, và model sẽ bị "khóa chặt" vào schema đó, trả về đúng các trường (fields) mà bạn yêu cầu, không bao giờ trượt.

---

## 3. What We Will Build

Trong bài này, chúng ta sẽ viết `src/experiments/06_structured_output.py` để:
1. Yêu cầu AI đóng vai một "Trợ lý trích xuất dữ liệu" (Data Extraction Assistant).
2. Trích xuất thông tin Món ăn, Giá tiền, và Phân loại từ một đoạn review nhà hàng hỗn độn.
3. Ép output về JSON và dùng thư viện `json` của Python để bóc tách (parse) nó thành Dictionary thực thụ.
4. Lấy dữ liệu đó in ra màn hình một cách đẹp đẽ.

---

## 4. Code Implementation

Hãy xem `src/experiments/06_structured_output.py`. Chạy thử nghiệm bằng lệnh:
```bash
python -m src.experiments.06_structured_output
```

---

## 5. Xử lý lỗi (Error Handling) - Bắt buộc trong Production

Khi parse JSON từ LLM bằng `json.loads()`, bạn **phải** dùng `try...except json.JSONDecodeError`. 
Dù model có thông minh đến đâu, đôi khi nó vẫn có thể in dư một dấu phẩy (`,`) hoặc quên đóng ngoặc nhọn (`}`). Nếu không bắt lỗi, toàn bộ ứng dụng của bạn sẽ crash.

Một số thư viện cao cấp như `LangChain` hay `Instructor` sẽ tự động bắt lỗi này và... gửi request mắng LLM: *"JSON của mày bị lỗi ở dòng số 3, sửa lại ngay"*.

---

## 6. Checkpoint

- [ ] Hiểu tại sao JSON lại quan trọng trong việc build Agentic AI.
- [ ] Nắm được cách ép format bằng Prompt và `response_format`.
- [ ] Chạy thành công file thực nghiệm và hiểu hàm `json.loads()`.
- [ ] Luôn nhớ phải bọc `try...except` khi parse output của LLM.

---

## 7. Next Lesson

Bài tiếp theo: **Lesson 07 — Tool Calling (Function Calling)**.
Bây giờ chúng ta đã có JSON. Chúng ta có thể dùng JSON này để bảo Python tự động... gửi email, tra thời tiết, tìm kiếm Google. Đây chính là bước đột phá đưa AI từ một "con chatbot gõ phím" thành một **Agent có khả năng hành động**. Hẹn gặp bạn ở bài sau!
