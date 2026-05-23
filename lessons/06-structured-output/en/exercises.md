# Lesson 06 Exercises

## Exercise 1 — Handling JSON Errors
Open `src/experiments/06_structured_output.py`.
Intentionally corrupt the LLM's output by injecting some text right before parsing the JSON (just above the `parsed_data = json.loads(...)` line):
```python
json_string = "Here is your result: \n" + json_string
```
Run the script again. Did your program crash?
Wrap the `json.loads` call inside a `try...except json.JSONDecodeError` block to print a friendly error message instead of letting the program die.

## Exercise 2 — Modifying the JSON Prompt
In the experiment script, modify the prompt to extract an additional field: "sentiment" (The sentiment of the review: "positive", "negative", "neutral").
Run the script again and verify if the returned JSON includes the "sentiment" key.

## Exercise 3 — (Advanced Optional) Pydantic
If you are familiar with Python, try installing the `pydantic` library (`pip install pydantic`).
Write a model:
```python
from pydantic import BaseModel

class MenuItem(BaseModel):
    dish_name: str
    price: int
    category: str
```
After `json.loads` finishes, pass that dictionary into `MenuItem(**parsed_data)`. If the data is missing or has the wrong type (e.g., price is returned as a string instead of an int), Pydantic will throw a validation error. This is exactly how production systems enforce data typing!
