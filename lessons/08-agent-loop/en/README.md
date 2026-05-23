# Lesson 08 — The Agent Loop

## Learning Goals

After Lesson 08, you will:
- Understand the core loop that gives AI Agents their autonomy: **The Agent Loop** (or ReAct Loop - Reason & Act).
- Automate the manual Tool Calling process we built in Lesson 07.
- Handle Multi-Tool Calling scenarios: LLMs calling multiple tools sequentially or in parallel to answer complex questions.

---

## 1. Limitations of Lesson 07

In the previous lesson, we hard-coded the flow in a straight line (Linear):
`User Asks -> LLM calls 1 tool -> Code executes 1 tool -> LLM synthesizes -> End`

But reality is much more complex. Imagine the user asks: *"Check the weather in Hanoi today. If it's sunny, send an email inviting Nam for a beer."*

What must the LLM do?
1. Decide to call `get_weather("Hanoi")`.
2. Read the `get_weather` result. It sees it's sunny.
3. Decide to call another function `send_email(to="Nam", subject="Beer", body="...")`.
4. Read the `send_email` result. Confirms success.
5. Synthesize and reply to user: *"It's sunny today, and I've sent the email to Nam!"*.

If we hard-code each step like in Lesson 07, we would need endless `if/else` statements. That's not AI; that's traditional programming.
How do we let the LLM **decide for itself** when to call more functions, how many functions to call, and when to stop?

---

## 2. The Agent Loop

Instead of a straight line, we drop the LLM into a `while True` loop. This loop only breaks when the LLM feels: "I have enough information to answer the user, no more tools are needed."

The Agent Loop workflow:
1. Send the entire chat history (with Tools) to the LLM.
2. The LLM returns a response.
3. **Check:**
   - If the LLM yields `tool_calls` $\rightarrow$ Execute ALL those tools, append the results to the chat history. (Loop back to Step 1).
   - If the LLM does NOT yield `tool_calls` (returns text only) $\rightarrow$ The loop ends (`break`). Print the final answer to the User.

Thanks to this loop, the LLM can call 1 tool, 10 tools, or zero tools depending purely on the user's prompt!

---

## 3. What We Will Build

In this lesson, we will write `src/experiments/08_agent_loop.py` to:
1. Create 2 mock tools: `get_weather(location)` and `get_stock_price(symbol)`.
2. Write a `while True` loop to automatically check for `tool_calls`.
3. Challenge the LLM with a complex question: *"What is the weather in Hanoi, and what is Apple's stock price today?"* (Forcing the LLM to call both tools).

---

## 4. Code Implementation

Check out `src/experiments/08_agent_loop.py`.
Run the experiment with:
```bash
python -m src.experiments.08_agent_loop
```

---

## 5. Checkpoint

- [ ] Understand why we must use a `while True` loop instead of a single API call.
- [ ] Run the experiment and read the logs: Watch the LLM autonomously decide to call 2 tools AT THE SAME TIME (Parallel Tool Calling) to gather enough info.
- [ ] Witness the power of automation: Whether the user asks for 1 or 10 pieces of information, the loop handles it flawlessly.

---

## 6. Next Lesson

Next up: **Lesson 09 — Building the Mini Agent Architecture**.
We have learned all the scattered puzzle pieces: LLM API, Memory, Structured Output, Tools, and the Agent Loop. In Lesson 09, we will **bring them all together** to create a complete, clean, OOP-style `Agent` class, heavily inspired by the OpenClaw framework!
