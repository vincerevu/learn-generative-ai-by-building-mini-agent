# Lesson 01: Python Project Architecture for LLM Apps

## Learning Goals
- Structure a clean, production-ready Python project.
- Set up a configuration system (Config) via environment variables (`.env`) using Pydantic.
- Implement a Logging system to monitor the application instead of using `print()`.
- Use standard Python Type Hinting.
- Understand package organization (modules, `__init__.py` files).

## Why This Matters
Many beginners write their entire LLM code in a single Jupyter Notebook or a massive `app.py` file.
This is fine for simple demos, but when building a real "AI Agent" with multiple tools, memory, and RAG, lacking architecture from the start will make the project messy and hard to scale.
"A good architecture makes the code readable, testable, and maintainable."

## Mental Model
`App Entry (main.py)` -> `Config Module (config.py)` + `Logging Module (logger.py)` -> `Core Logic (Agent, RAG, Tools)`

## Core Concepts
1. **Config Management**: Read environment variables safely instead of hardcoding them. (We use `pydantic-settings`).
2. **Logging**: Track application progress instead of printing to the screen. It helps to easily trace bugs on a server.
3. **Typing**: Helps IDEs (like VS Code) suggest code and warn about errors before running the code.

## What We Will Build
We have built (and will build):
1. `src/config.py`: The project configuration file.
2. `src/logger.py`: A centralized logging module.
3. `src/main.py`: The main entry point to run the app.
4. `__init__.py`: Empty files to tell Python that this directory is a module.

## Step-by-Step Implementation

### 1. The `logger.py` module
Create `src/logger.py` with the following basic content:

```python
import logging
import sys

def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        console_handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
    return logger
```

### 2. Typing in `main.py`
Update your `src/main.py` file to include Type Hints and use the Logger:

```python
from src.config import settings
from src.logger import get_logger

# Get logger for the current file
logger = get_logger(__name__)

def run_agent() -> None:
    """Main entry point for the Mini Agent."""
    logger.info("Initializing Mini AI Agent...")
    logger.info(f"Using LLM Model: {settings.openai_model}")
    
    # AI Agent logic will go here
    logger.info("Agent is ready!")

if __name__ == "__main__":
    run_agent()
```

## How to Test This
Open your terminal and run:
```bash
python -m src.main
```
You will see the output printed with the logger's format: `Time - src.main - INFO - Initializing Mini AI Agent...` instead of just printing the text using `print()`.

## Common Failure Cases
- **ModuleNotFoundError**: This happens if you call `python src/main.py` from outside the root directory and Python doesn't recognize `src` as a package. Be sure to run `python -m src.main` from the root folder.

## Production Notes
In a real production environment, logs are not just printed to the screen but also saved to files, or pushed to services like Datadog, Sentry, or AWS CloudWatch to monitor the health of the LLM App.

## Checkpoint
- You understand why you shouldn't use `print()` in production code.
- You understand how `src/config.py` bridges the code with the `.env` file.
- Your project is now ready and "clean" to integrate LLMs.

## Next Lesson
Lesson 02: LLM API Fundamentals.
