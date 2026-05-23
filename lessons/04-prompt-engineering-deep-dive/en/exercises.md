# Lesson 04 Exercises

## Exercise 1 — Improving a Bad Prompt
You have a bad prompt:
> "Write me a facebook post about a new AI course."

Use the 3 core principles (Clarity, Specificity, Context) to rewrite this prompt.
Requirements:
- Make the context clear (Who is the course for? How much does it cost?).
- Specify formatting (Use emojis, include a Call to Action, max 200 words).
- Run both prompts (bad and good) via the script or CLI to compare the difference.

## Exercise 2 — Create a Few-shot Prompt for Data Extraction
Write a prompt to extract "Name" and "Age" from a text snippet. Provide at least 2 examples (shots) in JSON format.
Example:
```text
Extract information from the following text into JSON format.
Example 1:
Input: "Mr. Nguyen Van A is 30 years old and works as an engineer."
Output: {"name": "Nguyen Van A", "age": 30}

Example 2:
...
```

## Exercise 3 — Leveraging Chain of Thought
One of the weaknesses of LLMs is math and character counting.
Try these 2 prompts:
- Prompt 1 (Zero-shot): "How many letter 'r's are in the word 'strawberry'?"
- Prompt 2 (Chain of Thought): "How many letter 'r's are in the word 'strawberry'? Let's think step by step, count each character one by one from left to right before giving the final answer."
Observe if the model answers correctly in Prompt 2.

## Exercise 4 — Update `main.py`
Open `src/main.py`. Update the default `system_message` currently passed into the `build_messages()` function. Instead of using a short string, import and pass the `SYSTEM_PROMPT` we just created in `src/agent/system_prompt.py`. From now on, your CLI app officially assumes the persona of **MiniClaw**!
