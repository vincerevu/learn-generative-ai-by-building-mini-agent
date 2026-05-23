# Lesson 05 — Context Window & Chat Memory

## Learning Goals

After Lesson 05, you will:
- Understand the true nature of "Memory" in AI applications.
- Grasp the concepts of **Context Window** and Token Limits.
- Build a custom `ChatMemory` system for our Agent from scratch.
- Solve the problem: "How do I prevent the bot from getting amnesia after every message?".

---

## 1. Mental Model: Dory the Goldfish

Most people mistakenly believe that: *When conversing with an AI, it remembers the ongoing conversation just like a human brain does.*

The reality is: **LLM APIs are completely Stateless.**
After every single API call, the system instantly "forgets" who you are and what you just said. It acts exactly like Dory the goldfish from Finding Nemo.

So why does ChatGPT seem to remember your previous questions?
It's a clever Software Engineering trick. **We must package the ENTIRE chat history and send it along with every new question to the API.** 
For every turn in the conversation, the LLM reads everything from the very beginning to understand the context before generating the next sentence.

---

## 2. What is a Context Window?

Because we constantly resend the entire chat history, the conversation payload gets longer and longer. But an LLM cannot read an infinitely long text block.

The **Context Window** is the maximum length of text the model can read and process in a SINGLE API call. It is measured in **Tokens** (roughly 3/4 of an English word).
- The old GPT-3 had a Context Window of `4,096 tokens` (~3000 words).
- GPT-4 has `8,192 tokens`.
- GPT-4 Turbo / GPT-4o currently boasts `128,000 tokens` (equivalent to a 300-page book).
- Google Gemini 1.5 Pro goes up to an astonishing `2,000,000 tokens`.

### The Problems
1. **Cost:** APIs charge you based on input tokens. If you send a chat history of 10,000 tokens every time you say "Hi", you will burn through money extremely fast.
2. **Overflow:** If the chat history exceeds the Context Window limit, the API will either crash and throw an error, or the model will suffer from "forgetting" the beginning of the text.

---

## 3. Memory Strategies

To prevent the Context Window from overflowing, AI Engineers use several strategies:

1. **Sliding Window Memory:** Keep only the last $N$ messages (e.g., 10 messages) and delete older ones. Very easy to implement, but the bot will lose its "long-term memory".
2. **Token Buffer Memory:** Similar to Sliding Window, but instead of counting messages, we count tokens to ensure we never hit the API limit.
3. **Summary Memory:** Run a background LLM call to summarize the old messages into a short paragraph, then inject that summary into the System Prompt.
4. **Vector Database / Long-term Memory:** (We will cover this in the RAG lessons) Store the entire chat history in a Vector Database. When a new question comes in, use AI to "search" for the most relevant past conversations and inject them into the context.

---

## 4. What We Will Build

In this lesson, we will implement **Sliding Window Memory** (saving history but with a message limit).
1. Create a `ChatMemory` class in `src/agent/memory.py`. This class will:
   - Store the `system_prompt`.
   - Provide `add_user_message` and `add_assistant_message` functions.
   - Provide a `get_messages()` function that returns the standard LLM API format.
2. Integrate `ChatMemory` into `src/main.py`.
3. Run `src/experiments/05_memory.py` to prove that memory works.

---

## 5. Code Implementation

Check out `src/agent/memory.py` and see how it is utilized in `src/main.py`.

To run the experiment:
```bash
python -m src.experiments.05_memory
```

---

## 6. Evaluation & Observations

In the experiment file:
- Turn 1: We tell the bot our name is Alice.
- Turn 2: We ask for our name. Because we passed the full memory array, the bot correctly replies "Alice".
Open `src/main.py` and test it yourself. Tell it your name, chat about something else, then ask it "Do you remember my name?".

---

## 7. Checkpoint

- [ ] Truly understand what Memory is in the context of LLMs.
- [ ] Grasp what a Context Window is and why it matters.
- [ ] Successfully run the experiment and test memory in `main.py`.
- [ ] Restructure the codebase cleanly using the `ChatMemory` class.

---

## 8. Next Lesson

Next up: **Lesson 06 — Structured Output**.
Currently, our LLM only returns prose-style text. However, in programming, we need strict data formats like JSON so our code can parse and execute logic. How do we force an LLM to generate 100% valid, error-free JSON? See you in the next lesson.
