# Lesson 05 — Context Window & Chat Memory

## Mục tiêu bài học

Sau Lesson 05, bạn sẽ:
- Hiểu bản chất thực sự của khái niệm "Trí nhớ" (Memory) trong AI.
- Nắm được khái niệm **Context Window** và Token Limit.
- Tự tay build một hệ thống `ChatMemory` đơn giản cho Agent.
- Giải quyết bài toán: "Làm sao để bot không bị mất trí nhớ sau mỗi tin nhắn?".

---

## 1. Mental Model: Người cá vàng Dory

Đa số mọi người lầm tưởng rằng: *AI đang trò chuyện với mình, nó sẽ ghi nhớ giống như cách não người ghi nhớ.*

Sự thật là: **LLM API hoàn toàn Stateless (Không lưu trạng thái).**
Sau mỗi lần bạn gọi API và nó trả về kết quả, API đó lập tức "quên" sạch bạn là ai và vừa nói gì. Nó giống hệt cô cá vàng Dory trong phim Finding Nemo.

Vậy tại sao ChatGPT lại có vẻ như nhớ được câu hỏi trước đó của bạn?
Đó là một "cú lừa" của kỹ thuật phần mềm (Software Engineering). **Chúng ta phải đóng gói TOÀN BỘ lịch sử chat cũ, gửi kèm với câu hỏi mới vào API.** 
Mỗi lần chat, LLM đọc lại từ đầu đến cuối toàn bộ lịch sử để hiểu bối cảnh, rồi mới sinh ra câu tiếp theo.

---

## 2. Context Window (Cửa sổ ngữ cảnh) là gì?

Do chúng ta phải liên tục gửi lại toàn bộ lịch sử chat, đoạn hội thoại sẽ ngày càng dài ra. Nhưng LLM không thể đọc được một đoạn text dài vô hạn.

**Context Window** chính là giới hạn độ dài tối đa mà model có thể đọc và hiểu trong MỘT LẦN gọi API. Nó được đo bằng **Token** (khoảng 3/4 của 1 từ tiếng Anh).
- GPT-3 ngày xưa có Context Window là `4,096 tokens` (~3000 từ).
- GPT-4 là `8,192 tokens`.
- GPT-4 Turbo / GPT-4o hiện nay là `128,000 tokens` (bằng một cuốn sách dày 300 trang).
- Google Gemini 1.5 Pro lên tới `2,000,000 tokens`.

### Vấn đề gặp phải
1. **Chi phí (Cost):** API tính tiền dựa trên số token đầu vào. Nếu bạn gửi lại lịch sử chat dài 10,000 tokens mỗi lần hỏi, bạn sẽ đốt tiền rất nhanh.
2. **Quá tải (Overflow):** Nếu lịch sử chat dài vượt quá Context Window, API sẽ ném lỗi (Crash) hoặc model sẽ bắt đầu "quên" phần đầu.

---

## 3. Các chiến lược lưu trữ bộ nhớ (Memory Strategies)

Để giải quyết vấn đề Context Window bị đầy, các AI Engineer có các giải pháp sau:

1. **Sliding Window Memory (Bộ nhớ cửa sổ trượt):** Chỉ giữ lại $N$ tin nhắn gần nhất (vd: 10 tin nhắn), xóa các tin cũ hơn. Rất dễ làm, nhưng bot sẽ bị "mất trí nhớ dài hạn".
2. **Token Buffer Memory:** Giống Sliding Window, nhưng thay vì đếm số tin nhắn, chúng ta đếm số token để đảm bảo không bao giờ bị nổ API.
3. **Summary Memory (Bộ nhớ tóm tắt):** Dùng một lệnh gọi LLM ngầm ở background để tóm tắt các tin nhắn cũ lại thành 1 đoạn văn ngắn, sau đó nhét đoạn văn đó vào System Prompt.
4. **Vector Database / Long-term Memory:** (Sẽ học ở bài RAG) Lưu toàn bộ lịch sử chat vào Database dưới dạng vector. Khi user hỏi câu mới, dùng AI để "tìm kiếm" các phần lịch sử liên quan nhất rồi nhét vào ngữ cảnh.

---

## 4. What We Will Build

Trong bài này, chúng ta sẽ bắt đầu với **Sliding Window Memory** (Lưu toàn bộ nhưng giới hạn tin nhắn).
1. Viết class `ChatMemory` tại `src/agent/memory.py`. Class này sẽ:
   - Lưu trữ `system_prompt`.
   - Cung cấp hàm `add_user_message` và `add_assistant_message`.
   - Cung cấp hàm `get_messages()` trả về format chuẩn của LLM API.
2. Tích hợp `ChatMemory` vào `src/main.py`.
3. Chạy `src/experiments/05_memory.py` để xem chứng minh.

---

## 5. Code Implementation

Hãy xem `src/agent/memory.py` và cách nó được gọi trong `src/main.py`.

Để kiểm tra:
```bash
python -m src.experiments.05_memory
```

---

## 6. Evaluation & Observations

Trong file thực nghiệm:
- Lần gọi số 1: Ta báo cho bot biết tên mình là Alice.
- Lần gọi số 2: Hỏi lại tên. Vì truyền đủ memory array, bot sẽ trả lời đúng tên Alice.
Bạn hãy mở file `src/main.py` và chat thử. Hãy nói "Tên tôi là [Tên bạn]", sau đó chat vài câu khác, rồi hỏi "Bạn có nhớ tên tôi không?".

---

## 7. Checkpoint

- [ ] Hiểu được bản chất thực sự của Memory là gì.
- [ ] Biết được Context Window là gì và tại sao nó quan trọng.
- [ ] Chạy thành công experiment và test memory trên `main.py`.
- [ ] Cấu trúc code sạch sẽ hơn với class `ChatMemory`.

---

## 8. Next Lesson

Bài tiếp theo: **Lesson 06 — Structured Output**.
Hiện tại LLM chỉ trả về Text dạng văn xuôi. Nhưng trong lập trình, ta cần data định dạng chuẩn như JSON để code có thể parse và chạy logic. Làm sao ép LLM sinh ra JSON chuẩn 100% không bao giờ lỗi? Hẹn bạn ở bài sau.
