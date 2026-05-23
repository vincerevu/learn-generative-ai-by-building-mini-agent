# Lesson 05 Exercises

## Exercise 1 — Testing the Sliding Window Limit
In the `src/agent/memory.py` file, we set `max_messages = 10`.
Try chatting with `main.py` like this:
1. "My secret password is 'BlueRose'."
2. Send 10 consecutive junk messages (e.g., "Hi", "Hello", "Test"...).
3. Ask again: "What is my secret password?".
Observe if the model can answer correctly. Why or why not?

## Exercise 2 — Changing the Window Size
Try modifying the `max_messages = 4` parameter when initializing `ChatMemory` in `src/main.py`.
Then chat with the bot and see how quickly "amnesia" sets in.

## Exercise 3 — Token Counter (Advanced - Optional)
Instead of counting the number of messages (`max_messages`), try using OpenAI's `tiktoken` library to count the number of tokens.
1. Install it via `pip install tiktoken`.
2. Modify the `get_messages()` function in `ChatMemory` so it counts the total tokens of the messages (starting from the newest to oldest). If the total tokens exceed `max_tokens = 500`, it truncates the older messages.
Hint:
```python
import tiktoken
encoding = tiktoken.get_encoding("cl100k_base")
num_tokens = len(encoding.encode(text))
```
