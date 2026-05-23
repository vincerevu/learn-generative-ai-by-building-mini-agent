# Lesson 0: Environment Setup and Project Structure

Welcome to **Mini LLM Engineer**.

This is a project-based Generative AI and LLM Engineering learning repo. Instead of learning isolated concepts, we will gradually build one complete project: a **Mini Personal AI Agent**.

By the end of this series, our agent will be able to:

- Chat with users
- Remember conversation history
- Answer questions from documents using RAG
- Use tools
- Route workflows with LangGraph
- Load simple skills
- Expose an API with FastAPI
- Provide a UI with Streamlit
- Store long-term memory
- Log and evaluate basic results

In Lesson 0, we will not call the LLM API yet. The goal of this lesson is to set up a clean project foundation for the rest of the course.

---

## Goals

By the end of this lesson, you will be able to:

- Understand how this repo is organized
- Create a Python virtual environment
- Install dependencies
- Use a `.env` file (Including configuring OpenAI-compatible APIs like Local LLM, DeepSeek...)
- Understand why API keys should not be committed to GitHub
- Understand the current folder structure
- Run the first setup check script

---

## 1. Prerequisites

You should have:

- Python 3.10+
- Git
- VS Code or Cursor
- Terminal / PowerShell

You should know basic Python:

- Variables
- Functions
- Lists / dictionaries
- Imports
- Running Python files

You do not need to know yet:

- Advanced Machine Learning
- Deep Learning
- LangChain
- LangGraph
- RAG
- Vector databases
- Docker

We will learn those step by step in later lessons.

---

## 2. Current project structure

The current project structure looks like this:

```text
learn-generative-ai-by-building-mini-agent/
├── docs/
├── examples/
├── lessons/
│   └── 00-setup/
│       ├── en/
│       └── vi/
├── src/
│   ├── agent/
│   ├── api/
│   ├── llm/
│   ├── memory/
│   ├── rag/
│   ├── skills/
│   ├── tools/
│   ├── ui/
│   └── __init__.py
├── tests/
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt

---

## 3. Environment configuration (.env)

In this project, we use the `python-dotenv` library to load API Keys and configurations from the `.env` file. This file will **never** be committed to GitHub to keep your keys secure.

1. Copy the `.env.example` template file to `.env`
   - Windows: `copy .env.example .env`
   - macOS/Linux: `cp .env.example .env`
2. Open the `.env` file and fill in your configuration:

```env
# Default is using OpenAI
OPENAI_API_KEY=sk-proj-xxxxxx

# IF YOU USE LOCAL LLM OR DEEPSEEK/GROQ
# You can perfectly point LangChain to OpenAI-compatible APIs.
# For example, running LM Studio locally:
OPENAI_BASE_URL=http://localhost:1234/v1
LLM_MODEL=your-running-model-name
```

Save the file and you're done! The `Settings` class in `src/config.py` will automatically read these files for you to use throughout the tutorial.

---

## 4. Run your first check script

Open your terminal at the root directory (where the `.env` file is located) and run the following simple Python command to check your environment:

```bash
python -c "from src.config import settings; print(f'Model: {settings.openai_model}, Base URL: {settings.openai_base_url}')"
```
If it prints the exact values you just entered in your `.env` file, congratulations, you have successfully set up **Lesson 00**! You're ready to move on to Lesson 01.