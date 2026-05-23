# Lesson 07 — Tool Calling (Function Calling)

## Learning Goals

After Lesson 07, you will:
- Understand the greatest breakthrough that elevated LLMs from simple "Chatbots" into **AI Agents**: Tool Calling (also known as Function Calling).
- Master the lifecycle of a Tool Call.
- Know how to declare a tools schema for the OpenAI API.
- Build a simple tool (`get_weather`) from scratch and allow the LLM to invoke it autonomously.

---

## 1. The Problem: LLMs are Blind to Real-Time Data

If you ask ChatGPT (without internet access): "What is the weather in Hanoi today?".
It will reply: *"I am a language model trained up to 2023, I do not have access to real-time information..."*

An LLM is merely a static brain filled with pre-trained knowledge. For it to do real work, it needs **"Hands"** and **"Eyes"**.
- "Eyes" to read fresh data (Google Search, Querying Databases).
- "Hands" to perform actions (Send Emails, Delete Files).

This is exactly where **Tool Calling** comes in.

---

## 2. How does Tool Calling actually work?

Do not mistakenly believe that the LLM has the ability to natively execute your Python code. IT DOES NOT! The LLM runs zero code.
The actual flow of events is as follows:

1. **Declaration:** You provide the LLM with a list of available tools (in JSON Schema format). Example: *"I have a function named `get_weather`, it requires a `location` parameter (string)"*.
2. **Decision:** The user asks "How's the weather in Hanoi?". The LLM thinks: *"Ah, for this question I need to use the `get_weather` tool with `location = 'Hanoi'`"*.
3. **The LLM outputs JSON (Tool Call):** Instead of replying to the user with prose, the LLM returns a special message: `{"name": "get_weather", "arguments": {"location": "Hanoi"}}`.
4. **Your App executes the code (Execution):** Your Python code catches this special message. It parses the JSON and automatically calls *your* `get_weather("Hanoi")` function. Your code returns the result `"Sunny, 32 degrees"`.
5. **Reporting back (Feedback):** You send the result `"Sunny, 32 degrees"` back to the LLM.
6. **The LLM synthesizes (Response):** Based on the result, the LLM finally replies to the user: *"The weather in Hanoi today is sunny and 32 degrees!"*.

As you can see, the core of Tool Calling is simply **Structured Output** (Lesson 06) combined with **Your programming logic**!

---

## 3. What We Will Build

In this lesson, we will write `src/experiments/07_tool_calling.py` to:
1. Define a mock Python function: `get_weather(location)`.
2. Define its JSON schema to introduce the tool to the LLM.
3. Chat with the LLM and observe how it autonomously chooses to invoke `get_weather` when asked about the weather.
4. Execute the Python function, grab the result, and feed it back to the LLM to get the final answer.

---

## 4. Code Implementation

Check out `src/experiments/07_tool_calling.py`.
Run the experiment with:
```bash
python -m src.experiments.07_tool_calling
```

---

## 5. Checkpoint

- [ ] Understand that the LLM DOES NOT run code. It only outputs JSON for YOUR code to run.
- [ ] Grasp the 6-step lifecycle of Tool Calling.
- [ ] Successfully run the experiment and watch the LLM synthesize its final answer from your function's data.

---

## 6. Next Lesson

Next up: **Lesson 08 — The Agent Loop**.
In this lesson (07), we are hard-coding the logic to catch the tool call and execute the function exactly once. But what if the LLM needs to call 3 tools sequentially? How do we fully automate this process? That is the **Agent Loop** - the beating heart of any autonomous AI system!
