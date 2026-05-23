# Lesson 08 Exercises

## Exercise 1 — A More Complex Tool
In `src/experiments/08_agent_loop.py`, add a 3rd tool named `calculate(expression: str)`.
1. Write a Python function that takes a mathematical expression (e.g., `"100 * 24"`) and returns the result using Python's `eval()` function. (Note: `eval` is dangerous in production, but fine for this exercise).
2. Add the JSON schema for the `calculate` tool.
3. Change the `user_prompt` to: *"What's the weather in Hanoi today? And if I want to buy 100 shares of Apple, how much will it cost me?"*
4. Observe the loop: The LLM will have to call `get_stock_price("AAPL")` first, and then sequentially call `calculate("100 * <AAPL_price>")`. This is Sequential Tool Calling!

## Exercise 2 — Loop Limit (Max Iterations)
The current `while True` loop has a severe risk: If the LLM hallucinates and continuously calls a tool over and over without stopping, your code will run into an Infinite Loop and burn through your API budget.
Add a counter `iteration = 0` and limit the loop to a maximum of `MAX_ITERATIONS = 5`. If it exceeds this, use `break` and print a warning message "Max iterations exceeded".

## Exercise 3 — Autonomous Error Handling
If a tool crashes (e.g., `get_stock_price` raises an Exception due to a bad parameter), our current program will completely crash.
Add a `try...except` block around the line `function_result = func_to_call(**func_args)`.
If an error occurs, instead of crashing the program, set `function_result = f"Error: {str(e)}"`. Then, send this error string back to the LLM.
The LLM will read the error and *might* autonomously decide to call the function again with corrected parameters! (This is an extremely powerful self-healing capability of Agents).
