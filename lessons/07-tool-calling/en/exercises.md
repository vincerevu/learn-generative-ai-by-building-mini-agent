# Lesson 07 Exercises

## Exercise 1 — Adding Parameters to the Mock Function
In the `src/experiments/07_tool_calling.py` file, the `get_weather` function currently only takes a `location` parameter.
Try modifying this function to accept an additional `unit` parameter ("celsius" or "fahrenheit").
1. Update the Python function's code.
2. Update the `tools_schema` to inform the LLM about this new `unit` parameter (it is a string, and you can use `enum: ["celsius", "fahrenheit"]`).
3. Run the script again and ask the LLM: "What is the weather in Hanoi today in Fahrenheit?".
Observe the LLM outputting a JSON that includes `unit="fahrenheit"`.

## Exercise 2 — Error Analysis
What happens if the LLM tries to call a function that doesn't exist (e.g., it outputs a JSON calling `get_time()` instead of `get_weather`)?
In the experiment script, we are currently checking `if tool_call.function.name == "get_weather"`. 
If it doesn't match, what does the program do? Try writing an `else` block to catch the error and feed it back to the LLM (e.g., send back a message: `"Error: Tool get_time does not exist."`).

## Exercise 3 — Exploring Multi-Tool Calling
An LLM can call multiple functions AT THE SAME TIME. Try changing your prompt to: "What is the weather like in Hanoi and Ho Chi Minh City today?".
Observe the `response.tool_calls` variable. You will see it is an Array containing 2 separate tool calls.
(In this lesson, we only handle the first tool call `tool_calls[0]`, but in the upcoming Agent Loop lesson, we will handle all of them).
