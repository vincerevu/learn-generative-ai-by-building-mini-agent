# Lesson 03 — Generation Parameters Deep Dive

## Mục tiêu bài học

Sau Lesson 03, bạn sẽ:
- Hiểu sâu về cách LLM chọn từ tiếp theo (next-token prediction) thông qua xác suất.
- Nắm vững ý nghĩa và cách sử dụng các tham số sinh văn bản (generation parameters) quan trọng:
  - `temperature`
  - `top_p`
  - `max_tokens`
  - `stop sequences`
  - `frequency_penalty`
  - `presence_penalty`
- Phân biệt được khi nào cần sự **Nhất quán (Determinism)** và khi nào cần sự **Sáng tạo (Creativity)**.
- Viết script để trực quan hóa sự khác biệt khi thay đổi các tham số này.

---

## 1. Mental Model: Cách LLM chọn từ tiếp theo

Để hiểu các tham số này, bạn cần hiểu nguyên lý cơ bản của LLM: **Next-token prediction (Dự đoán token tiếp theo)**.

Khi bạn đưa vào một prompt: `"Bầu trời màu"`, LLM không "suy nghĩ" ra câu trả lời. Nó tính toán xác suất cho hàng vạn token có thể xuất hiện tiếp theo:
1. `xanh` (90%)
2. `đỏ` (5%)
3. `đen` (4%)
4. `của` (0.9%)
...

Các tham số như `temperature` hay `top_p` chính là các bộ lọc can thiệp vào cách model bốc thăm (sample) từ danh sách xác suất này để chọn ra từ chiến thắng.

---

## 2. Các Generation Parameters Cốt Lõi

### 2.1 Temperature (Độ "điên")
- **Khoảng giá trị:** `0.0` đến `2.0` (tuỳ model).
- **Ý nghĩa:**
  - `temperature = 0.0`: Model luôn chọn token có xác suất cao nhất (Tham lam - Greedy). Kết quả gần như luôn giống nhau (Deterministic). Dùng cho code, extract data, tóm tắt.
  - `temperature = 0.7`: Model có thể thỉnh thoảng bốc trúng token xác suất thấp hơn. Dùng cho chat thông thường.
  - `temperature > 1.0`: Model bốc thăm rất ngẫu nhiên, tạo ra văn bản sáng tạo nhưng có thể vô nghĩa (Hallucination cao). Dùng cho sáng tác thơ, viết truyện.

### 2.2 Top_p (Nucleus Sampling)
- **Khoảng giá trị:** `0.0` đến `1.0`.
- **Ý nghĩa:** Thay vì chỉnh xác suất (như temperature), `top_p` cắt bỏ hẳn cái đuôi của danh sách xác suất.
  - `top_p = 0.9`: Model cộng dồn xác suất các token từ cao xuống thấp. Khi nào tổng đạt 90% thì dừng. Nó chỉ bốc thăm ngẫu nhiên trong nhóm 90% đó, bỏ qua 10% các từ "kỳ cục" ở dưới đáy.
- **Rule of thumb:** Dùng `temperature` hoặc `top_p`, không nên chỉnh cả hai cùng lúc vì rất khó kiểm soát.

### 2.3 Max Tokens
- **Ý nghĩa:** Giới hạn **số token tối đa** mà model được phép sinh ra ở đầu ra.
- **Công dụng:**
  - Tiết kiệm tiền (không cho model nói dông dài).
  - Tránh lỗi infinite loop của model.
- **Lưu ý:** Nó cắt cái rụp! Nếu bạn set `max_tokens = 5` cho prompt "Viết bài văn", nó sẽ trả về: "Trong cuộc sống chúng ta" và cắt ngang, không quan tâm câu chưa hoàn chỉnh.

### 2.4 Stop Sequences
- **Ý nghĩa:** Một danh sách các chuỗi ký tự (ví dụ: `["\n", "User:", "END"]`). Ngay khi model sinh ra chuỗi này, nó sẽ **lập tức dừng lại** và không trả về chuỗi đó.
- **Công dụng:**
  - Rất hay dùng để ép format đầu ra, hoặc ngăn model đóng vai user tự hỏi tự trả lời (trong các hệ thống completion cũ).

### 2.5 Frequency Penalty & Presence Penalty
- **Khoảng giá trị:** `-2.0` đến `2.0`.
- **Frequency Penalty:** Phạt model dựa trên **số lần** một từ đã xuất hiện trong văn bản nó vừa sinh ra. Số lần xuất hiện càng nhiều, hình phạt càng nặng $\rightarrow$ Giảm lặp từ, buộc model phải dùng từ vựng đa dạng hơn.
- **Presence Penalty:** Phạt model chỉ cần từ đó **đã từng xuất hiện** (dù 1 lần hay 100 lần phạt như nhau) $\rightarrow$ Ép model phải chuyển sang chủ đề mới thay vì kẹt ở một chủ đề.

---

## 3. What We Will Build

Thay vì update `src/main.py`, chúng ta sẽ viết một script dành riêng cho thực nghiệm tại `src/experiments/03_generation_params.py`. Script này sẽ:
1. Chạy 1 prompt với `temperature` thay đổi từ `0.0` -> `1.0` -> `2.0` để thấy model điên lên như thế nào.
2. Thử nghiệm `stop sequence` để chặn ngang một danh sách.
3. Thử nghiệm `frequency_penalty` để ép model không lặp từ.

---

## 4. Code Implementation

1. Mở file `src/llm/openai_client.py`, update method `chat` để hỗ trợ thêm các params: `top_p`, `frequency_penalty`, `presence_penalty`, `stop`.
2. Tạo file `src/experiments/03_generation_params.py` (Xem chi tiết code trong dự án).

Để chạy:
```bash
python -m src.experiments.03_generation_params
```

---

## 5. Evaluation & Observations

Sau khi chạy script, bạn sẽ rút ra các quan sát:

1. **Temperature = 0.0:** Hai lần chạy cho kết quả y hệt nhau. Rất đáng tin cậy cho Data Extraction.
2. **Temperature = 2.0:** Kết quả là một mớ rác (gibberish) hoặc dùng từ vựng rất dị, ngữ pháp lộn xộn.
3. **Stop Sequence:** Model đếm "1, 2" và dừng tắp lự khi chuẩn bị gõ "3.". 
4. **Frequency Penalty:** Khi penalty cao, model cố gắng vặn vẹo câu chữ để dùng các từ đồng nghĩa thay cho từ bị cấm, hoặc văn phong trở nên cứng nhắc hơn.

---

## 6. Common Failure Cases

- **"Tại sao tôi set temperature=0 mà đôi khi nó vẫn ra kết quả khác nhau?"**
  - Thực tế API của các hãng (kể cả OpenAI) có độ nhiễu phần cứng (floating point math) trên GPU/TPU, nên `temp=0` vẫn có một tỷ lệ cực nhỏ khác biệt. Nếu cần strict determinism, hãy tìm hiểu tham số `seed`.
- **"Tại sao app của tôi bị cắt mất câu trả lời giữa chừng?"**
  - Do bạn vô tình set `max_tokens` quá thấp. Nhớ rằng `max_tokens` là số token sinh ra, không phải số lượng từ.

---

## 7. Production Notes

- **Data Extraction / JSON Output / Code Generation:** LUÔN LUÔN set `temperature = 0.0` (hoặc tối đa 0.1).
- **Creative Writing / Chatbot / Brainstorming:** Dùng `temperature` từ `0.7` đến `1.0`.
- **Chống Spam:** Dùng `max_tokens` ở mọi request để đảm bảo an toàn cho túi tiền, phòng trường hợp model bị "ảo giác" và lặp lại 1 câu hàng chục nghìn lần.

---

## 8. Checkpoint

- [ ] Hiểu Next-token prediction.
- [ ] Phân biệt Temperature và Top_p.
- [ ] Cập nhật `OpenAIClient` hỗ trợ full params.
- [ ] Chạy thành công file `03_generation_params.py` và quan sát kết quả.

---

## 9. Next Lesson

Bài tiếp theo: **Lesson 04 — Prompt Engineering Deep Dive**.
Bạn đã hiểu cách "chỉnh cần gạt" của model, giờ là lúc học cách "nói chuyện" với nó sao cho hiệu quả.
