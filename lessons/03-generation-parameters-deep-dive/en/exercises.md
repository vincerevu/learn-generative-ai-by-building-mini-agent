# Lesson 03 Exercises

## Exercise 1 — Top_p vs Temperature
Create a new function `run_top_p_experiment()` inside `src/experiments/03_generation_params.py`.
- Keep `temperature=1.0` (fixed).
- Loop through `top_p` values: `0.1`, `0.5`, `0.9`.
- Use a prompt that requires creativity: "Write one sentence describing a bizarre alien creature."
- Observe and document how the vocabulary richness changes as `top_p` increases.

## Exercise 2 — Breaking the Max Tokens Limit
- Call the API with this prompt: "Summarize the history of World War II in 500 words."
- Intentionally set `max_tokens=20`.
- Catch the response and inspect the `finish_reason` variable inside `response.choices[0]` (you will need to update the `LLMResponse` dataclass in `openai_client.py` to store this `finish_reason` field).
- If `finish_reason == "length"`, print a red warning message to the user: `[WARNING] The answer was cut short due to max_tokens limit!`.

## Exercise 3 — Presence Penalty to Avoid Topic Repetition
- Prompt: "Name some red fruits."
- Run 1 with `presence_penalty=0.0`. The model will likely list watermelon, apple, strawberry...
- Run 2 with `presence_penalty=2.0`.
- Run 3 with `presence_penalty=-2.0` (which actively encourages the model to repeat itself). Observe if the text gets stuck looping the exact same words.

## Exercise 4 — Using Stop Sequence as a Guardrail
Imagine you are parsing data line by line to save costs.
- Prompt: "Translate the following words into Vietnamese: 1. Apple 2. Banana 3. Cat 4. Dog"
- But you only want the results for the first two words to save tokens.
- Set `stop=["3."]` or `stop=["3. Cat"]` to abruptly cut off the model right before it attempts to translate the third word.
