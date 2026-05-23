# Lesson 02 Exercises

## Exercise 1 — Create `ask_llm()`
Create a helper function:
```python
def ask_llm(user_message: str) -> str:
    ...
```
This function should use `OpenAIClient` internally and only return the raw text (string) instead of the `LLMResponse` object.

## Exercise 2 — Add metadata logging
Modify your application to print the following information to the console:
- model
- latency_ms
- input_tokens (prompt_tokens)
- output_tokens (completion_tokens)
- total_tokens

## Exercise 3 — Create a JSONL log file
Every time you call the LLM, automatically append a new line (in JSON format) to the file: `examples/outputs/llm_calls.jsonl`

Example format:
```json
{
  "user_message": "Explain LLM simply",
  "model": "gpt-4o-mini",
  "latency_ms": 1200,
  "usage": {
    "prompt_tokens": 20,
    "completion_tokens": 100,
    "total_tokens": 120
  },
  "answer": "..."
}
```

## Exercise 4 — CLI loop
Update `src/main.py` to use a `while True` loop, allowing the user to ask multiple questions continuously:
```text
Ask: ...
Assistant: ...

Ask: ...
Assistant: ...

Ask: exit
Goodbye!
```
*Note:* In this exercise, you don't need memory yet; each question sent to the LLM is completely independent of previous ones.

## Exercise 5 — Error-friendly CLI
Add a `try...except` block in `src/main.py`.
If the API key is missing or the API call fails, instead of crashing the app with a long stack trace, print a user-friendly message.
Example:
```text
Could not call LLM API. Please check your API key or network connection.
```
