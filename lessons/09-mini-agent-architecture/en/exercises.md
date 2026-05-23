# Lesson 09 Exercises

## Exercise 1 — Adding a Tool to the Agent
You no longer need to modify the `Agent` class because the architecture is complete. Try adding a new tool to it in `src/main.py`.
1. Write a `get_current_time(timezone: str = "Asia/Ho_Chi_Minh")` function that returns the current time.
2. Write the JSON schema for that function.
3. Register it with the `tool_registry` before injecting it into the `Agent`.
4. Run `main.py` and ask MiniClaw: "What time is it?". Check if it successfully calls your function.

## Exercise 2 — Auto-saving History to a File
An advanced challenge for the `ChatMemory` class (in `src/agent/memory.py`).
Instead of only keeping history in RAM (the `self.messages` list), write a `save_to_file(filename)` and a `load_from_file(filename)` function using Python's `json` library.
In `main.py`, when the program starts, call `agent.memory.load_from_file()`. When the program exits (user types `q`), call `agent.memory.save_to_file()`. 
Congratulations, you have just built "Persistent Memory" (Long-term memory) for your Agent!
