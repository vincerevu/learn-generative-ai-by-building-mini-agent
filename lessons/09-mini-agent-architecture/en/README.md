# Lesson 09 — Building the Mini Agent Architecture

## Learning Goals

After Lesson 09, you will:
- Understand how to design an Object-Oriented Architecture (OOP) for an AI Agent.
- Transform the scattered experiment scripts from Lessons 0-8 into a complete, clean, and robust `src/agent/` module.
- Apply the `ToolRegistry` pattern to manage tools flexibly.
- Encapsulate the Agent Loop into the `run()` method of an `Agent` class.

---

## 1. The Problem with Previous Lessons

In lessons 0 to 8, we learned individual concepts (API Client, Memory, Tools, Agent Loop). However, our code consisted of scattered, linear scripts.
In the real world (like in LangChain, LlamaIndex, or OpenClaw), code isn't written this way. It must be modularized into Classes for reusability, extensibility, and maintainability.

Imagine you are building a real robot:
- **Brain:** `OpenAIClient` (Connects to the LLM)
- **Memory:** `ChatMemory` (Remembers conversations)
- **Hands:** `ToolRegistry` (List of available actions)
- **Persona:** `SYSTEM_PROMPT`
- **Nervous System (The Loop):** `Agent.run()`

Today, we will assemble all these parts into a complete machine!

---

## 2. Mini Agent Architecture

We will build the following directory structure:
```
src/
├── llm/
│   └── openai_client.py   # Core API logic
├── agent/
│   ├── memory.py          # Manages chat history
│   ├── system_prompt.py   # System prompt definition
│   ├── tools.py           # Class to register and manage tools
│   └── core.py            # The Agent class containing the ReAct loop
└── main.py                # The final application runner
```

### Key Pattern: ToolRegistry
Instead of creating a messy JSON file for the Tool Schema and a cumbersome Dictionary for Tool Functions (like in Lesson 08), we create a `ToolRegistry` class. Every time we want to add a new tool, we simply call `registry.register(name, func, schema)`. This class automatically manages the mapping and extracts the list of schemas for the LLM.

---

## 3. What We Will Build

1. Create `src/agent/tools.py` to define the `Tool` and `ToolRegistry` classes.
2. Create `src/agent/core.py` to define the `Agent` class. It will receive an `OpenAIClient`, initialize a `ChatMemory`, accept a list of tools, and expose a `run(user_prompt)` method.
3. Refactor `src/main.py`. Now `main.py` will be incredibly concise and clean: It simply initializes the Agent and runs an interactive console loop with the User.

---

## 4. Code Implementation

Please review the following files:
- `src/agent/tools.py`
- `src/agent/core.py`
- `src/main.py`

To run the complete Mini Agent:
```bash
python -m src.main
```

---

## 5. Checkpoint

- [ ] Understand the role of each Class within the AI Agent architecture.
- [ ] Appreciate the elegance of OOP in encapsulating complex logic (Memory, Loop, Tools) into a unified structure.
- [ ] Successfully run `main.py`, chat interactively with the AI, and verify that it retains memory and calls tools accurately.

---

## 6. Next Lesson

Next up: **Lesson 10 — Advanced System Prompts & Guardrails**.
The architecture is complete! Now it's time to turn our MiniClaw into a "True Expert" by embedding advanced Prompt Engineering techniques (Internal Chain of Thought, Deep Persona, and Guardrails against jailbreaks).
