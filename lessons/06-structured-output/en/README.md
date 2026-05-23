# Lesson 06 — Structured Output

## Learning Goals

After Lesson 06, you will:
- Understand why Structured Output is the backbone of all real-world AI applications.
- Know how to force LLMs to return strict JSON using Prompting and System constraints.
- Learn how to parse JSON and handle errors (Error Handling) when the LLM outputs invalid text.
- Get familiar with the `response_format` parameter in the OpenAI API.

---

## 1. The Problem with Unstructured Text

So far, our MiniClaw is a conversational chatbot. Text goes in, prose text comes out.
But imagine you are building an AI to read job resumes (CVs), and you need to extract the Name, Email, and Phone Number to save into a Database.

If the LLM replies: *"Hello, I found his name is John Doe, and his email is john@gmail.com. Have a nice day!"*
=> **Your program will crash**. Code (Python/NodeJS) cannot "read" prose; it only understands structured data like Objects, Arrays, and Dictionaries.

**Structured Output** (primarily JSON) is how we force the LLM to stop being a "creative writer" and start being a "precise data transformation engine".

---

## 2. How to force LLMs to output JSON?

There are 3 levels to solve this, from easiest to hardest:

### Level 1: Prompt Engineering
Simply demand it in the System Prompt:
> "Return ONLY valid JSON. Do not add any explanations. Do not wrap it in markdown blockticks (```json)."

Provide a Few-shot example for the model to mimic. This is the universal method that works on all models. However, occasionally the model might still output a conversational greeting, causing a JSON parse error.

### Level 2: Using `response_format` (API Level)
The OpenAI API provides a parameter: `response_format={"type": "json_object"}`.
When enabled, the API will **guarantee** that the output is syntactically valid JSON.
*Note:* Even with this flag, you MUST still instruct the model to produce JSON in your system prompt, otherwise the API may throw an error.

### Level 3: Strict Structured Outputs (JSON Schema)
The latest models (like `gpt-4o`) fully support Structured Outputs. You define a strict Schema (using a library like Pydantic), pass it to the API, and the model is "locked" into that schema. It will return exactly the fields you requested, with 100% reliability.

---

## 3. What We Will Build

In this lesson, we will write `src/experiments/06_structured_output.py` to:
1. Ask the AI to act as a "Data Extraction Assistant".
2. Extract the Dish Name, Price, and Category from a messy restaurant review.
3. Force the output into JSON and use Python's built-in `json` library to parse it into a real Dictionary.
4. Print the extracted data beautifully.

---

## 4. Code Implementation

Check out `src/experiments/06_structured_output.py`. Run the experiment with:
```bash
python -m src.experiments.06_structured_output
```

---

## 5. Error Handling - Mandatory in Production

When parsing JSON from an LLM using `json.loads()`, you **must** use a `try...except json.JSONDecodeError` block.
No matter how smart the model is, it might occasionally output an extra comma (`,`) or forget a closing brace (`}`). If you don't catch this error, your entire application will crash.

Advanced frameworks like `LangChain` or `Instructor` will automatically catch these errors and... send a request back to scold the LLM: *"Your JSON is invalid at line 3, fix it immediately"*.

---

## 6. Checkpoint

- [ ] Understand why JSON is critical for Agentic AI.
- [ ] Grasp how to enforce formatting using Prompts and `response_format`.
- [ ] Successfully run the experiment and understand `json.loads()`.
- [ ] Always remember to wrap LLM output parsing in a `try...except` block.

---

## 7. Next Lesson

Next up: **Lesson 07 — Tool Calling (Function Calling)**.
Now that we have JSON, we can use this JSON to instruct Python to... send an email, check the weather, or search Google. This is the major breakthrough that elevates AI from a "typing chatbot" into an **Agent capable of taking action**. See you in the next lesson!
