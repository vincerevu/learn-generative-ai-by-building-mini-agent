# Bài tập Lesson 09

## Exercise 1 — Thêm Tool cho Agent
Bạn không cần phải sửa class `Agent` nữa vì kiến trúc đã hoàn thiện. Hãy thử thêm một tool mới cho nó ở file `src/main.py`.
1. Viết một hàm `get_current_time(timezone: str = "Asia/Ho_Chi_Minh")` trả về thời gian hiện tại.
2. Viết schema cho hàm đó.
3. Đăng ký nó vào `tool_registry` trước khi truyền vào `Agent`.
4. Chạy `main.py` và hỏi MiniClaw: "Bây giờ là mấy giờ rồi?". Xem nó có gọi hàm thành công không.

## Exercise 2 — Tự động lưu lịch sử vào File
Thử thách nâng cao cho class `ChatMemory` (file `src/agent/memory.py`).
Thay vì chỉ lưu lịch sử trên RAM (danh sách `self.messages`), hãy viết thêm hàm `save_to_file(filename)` và `load_from_file(filename)` dùng thư viện `json`.
Ở file `main.py`, khi chương trình bắt đầu, gọi `agent.memory.load_from_file()`. Khi chương trình thoát (bấm `q`), gọi `agent.memory.save_to_file()`. 
Chúc mừng, bạn vừa chế tạo xong tính năng "Persistent Memory" (Trí nhớ dài hạn) cho Agent!
