# Lesson 03 — Generation Parameters Deep Dive

## Learning Goals

After Lesson 03, you will:
- Deeply understand how LLMs select the next word (next-token prediction) through probabilities.
- Master the meaning and usage of key generation parameters:
  - `temperature`
  - `top_p`
  - `max_tokens`
  - `stop sequences`
  - `frequency_penalty`
  - `presence_penalty`
- Distinguish between when to need **Determinism** vs. **Creativity**.
- Write an experiment script to visualize the differences when these parameters change.

---

## 1. Mental Model: Next-Token Prediction

To understand these parameters, you must grasp the foundational principle of LLMs: **Next-token prediction**.

When you input a prompt: `"The sky is"`, the LLM doesn't "think" of an answer. It calculates probabilities for tens of thousands of potential next tokens:
1. `blue` (90%)
2. `red` (5%)
3. `dark` (4%)
4. `the` (0.9%)
...

Parameters like `temperature` or `top_p` are simply filters that intervene in how the model samples from this probability distribution to pick the winning token.

---

## 2. Core Generation Parameters

### 2.1 Temperature (The "Creativity/Chaos" Dial)
- **Range:** `0.0` to `2.0` (depending on the model).
- **Meaning:**
  - `temperature = 0.0`: The model always picks the token with the highest probability (Greedy decoding). The output is almost always identical (Deterministic). Use for code generation, data extraction, summarization.
  - `temperature = 0.7`: The model occasionally picks lower-probability tokens. Standard for natural-sounding chatbots.
  - `temperature > 1.0`: The model samples highly randomly, creating highly "creative" but potentially nonsensical text (High hallucination). Use for poetry or fiction.

### 2.2 Top_p (Nucleus Sampling)
- **Range:** `0.0` to `1.0`.
- **Meaning:** Instead of adjusting probabilities (like temperature), `top_p` entirely chops off the tail of the probability list.
  - `top_p = 0.9`: The model sums up probabilities from highest to lowest. Once it hits 90%, it stops and discards the bottom 10%. It then randomly picks only from that top 90% pool.
- **Rule of thumb:** Use either `temperature` OR `top_p`, but rarely both at the same time as the interplay is hard to predict.

### 2.3 Max Tokens
- **Meaning:** A hard limit on the **maximum number of output tokens** the model is allowed to generate.
- **Usage:**
  - Save costs (prevent the model from rambling).
  - Prevent infinite loop bugs.
- **Note:** It acts like a guillotine. If you set `max_tokens = 5` for an essay prompt, it might return "In our lives, we have" and suddenly stop, completely disregarding sentence completeness.

### 2.4 Stop Sequences
- **Meaning:** A list of strings (e.g., `["\n", "User:", "END"]`). The moment the model generates this exact string, it **instantly halts** generation and returns.
- **Usage:**
  - Heavily used to enforce output formats.
  - Used to prevent the model from simulating both the AI and the User in older completion paradigms.

### 2.5 Frequency Penalty & Presence Penalty
- **Range:** `-2.0` to `2.0`.
- **Frequency Penalty:** Penalizes the model based on **how many times** a word has appeared in the text it just generated. The more it appears, the heavier the penalty $\rightarrow$ Reduces repetition, forcing a wider vocabulary.
- **Presence Penalty:** Penalizes the model merely if a word **has appeared at all** (whether 1 time or 100 times, the penalty is the same) $\rightarrow$ Forces the model to shift to new topics rather than getting stuck on one subject.

---

## 3. What We Will Build

Instead of updating `src/main.py`, we will write a dedicated script for experiments at `src/experiments/03_generation_params.py`. This script will:
1. Run a prompt with `temperature` sweeping from `0.0` -> `1.0` -> `2.0` to observe chaos.
2. Experiment with `stop sequence` to abruptly cut off a numbered list.
3. Experiment with `frequency_penalty` to force the model to avoid repeating a word.

---

## 4. Code Implementation

1. Open `src/llm/openai_client.py` and update the `chat` method to accept: `top_p`, `frequency_penalty`, `presence_penalty`, `stop`.
2. Create `src/experiments/03_generation_params.py` (See project code for details).

To run:
```bash
python -m src.experiments.03_generation_params
```

---

## 5. Evaluation & Observations

After running the script, you should notice:

1. **Temperature = 0.0:** Two runs yield the exact same result. Highly reliable.
2. **Temperature = 2.0:** The result is either gibberish, bizarre vocabulary, or broken grammar.
3. **Stop Sequence:** The model counts "1, 2" and stops abruptly the moment it tries to type "3.".
4. **Frequency Penalty:** With a high penalty, the model twists its sentences to use synonyms instead of a banned word, making the tone feel slightly rigid or unnatural.

---

## 6. Common Failure Cases

- **"Why did I set temperature=0 but still get slightly different results sometimes?"**
  - Most API providers (including OpenAI) suffer from slight hardware noise (floating point math discrepancies) on GPUs/TPUs, so `temp=0` isn't mathematically 100% deterministic. If you need strict determinism, explore the `seed` parameter.
- **"Why did my app cut off the AI's answer mid-sentence?"**
  - You likely set `max_tokens` too low. Remember that `max_tokens` refers to tokens, not words.

---

## 7. Production Notes

- **Data Extraction / JSON Output / Code Generation:** ALWAYS set `temperature = 0.0` (or max 0.1).
- **Creative Writing / Chatbot / Brainstorming:** Use `temperature` from `0.7` to `1.0`.
- **Spam/Cost Guard:** Use `max_tokens` on every single request in production to safeguard your wallet against infinite-loop hallucinations.

---

## 8. Checkpoint

- [ ] Understand Next-token prediction.
- [ ] Differentiate between Temperature and Top_p.
- [ ] Update `OpenAIClient` to support the full suite of parameters.
- [ ] Successfully run `03_generation_params.py` and observe the distinct outputs.

---

## 9. Next Lesson

Next up: **Lesson 04 — Prompt Engineering Deep Dive**.
Now that you know how to "tune the dials" of the model engine, it's time to learn how to effectively "speak" to it.
