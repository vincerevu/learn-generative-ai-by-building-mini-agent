# Learn Generative AI by Building a Mini Agent

A beginner-friendly, project-based roadmap to learn **Generative AI** and **LLM Engineering** by building a mini personal AI agent from scratch.

This repository is designed for people who want to learn how modern LLM applications work in practice — not just by reading theory, but by building a real project step by step.

By the end of this project, you will build a **Mini OpenClaw-style AI Agent** that can chat, remember context, answer questions from documents, use tools, route tasks with LangGraph, and expose a simple UI/API.

---

## What You Will Build

We will gradually build a **Mini Personal AI Agent** with the following capabilities:

- Chat with users using an LLM
- Maintain conversation history
- Use prompt templates
- Return structured JSON output
- Create and search embeddings
- Answer questions from documents using RAG
- Use tools such as calculator, file reader, and todo manager
- Run an agent loop
- Route workflows with LangGraph
- Load simple skills
- Store long-term memory
- Expose APIs with FastAPI
- Provide a simple UI with Streamlit
- Log and evaluate agent outputs
- Optionally expose tools through MCP

---

## Who Is This For?

This repo is for:

- Beginners learning Generative AI
- Python developers who want to become LLM Engineers
- Students building AI projects for their portfolio
- Developers who want to understand RAG, agents, tools, and LangGraph
- Anyone who wants to build practical LLM applications from scratch

You do **not** need advanced ML/DL knowledge to start.

Basic Python is enough.

---

## Learning Philosophy

This repo follows a **project-based learning** approach.

Each lesson introduces one important concept, then applies it directly to the same growing project.

Instead of learning isolated topics like:

```text
Prompting
Embeddings
RAG
Tools
Agents
LangGraph
## Lesson Roadmap

This repository is organized as a step-by-step course. Each lesson introduces one core concept and adds one new feature to the same growing project: a Mini Personal AI Agent.

### Phase 0 — Project Setup

| Lesson | Topic | What You Build |
|---|---|---|
| 00 | Environment Setup & Project Structure | Set up Python environment, `.env`, dependencies, and the initial project structure |

---

### Phase 1 — LLM Basics

| Lesson | Topic | What You Build |
|---|---|---|
| 01 | Your First LLM API Call | Send a user message to an LLM and print the response |
| 02 | Prompt Engineering Basics | Create reusable prompt templates and control model behavior |
| 03 | Chat Memory | Store conversation history and make the assistant remember previous turns |
| 04 | Structured Output | Make the LLM return JSON output validated with Pydantic |

---

### Phase 2 — Embeddings and RAG

| Lesson | Topic | What You Build |
|---|---|---|
| 05 | Embeddings | Convert text into vectors and compare semantic similarity |
| 06 | Vector Database with Qdrant | Store and search vectors using Qdrant |
| 07 | Basic RAG | Build a document Q&A system using retrieval-augmented generation |
| 08 | RAG Evaluation | Evaluate answer quality, relevance, and faithfulness |

---

### Phase 3 — Tools and Agents

| Lesson | Topic | What You Build |
|---|---|---|
| 09 | Tool Calling | Let the assistant call simple tools like calculator, file reader, and todo manager |
| 10 | Agent Loop from Scratch | Build a simple Reason → Act → Observe → Answer loop |
| 11 | LangChain Basics | Refactor LLM, prompt, tools, and retriever logic with LangChain |
| 12 | LangGraph Workflow | Build a graph-based agent workflow with state, nodes, edges, and routing |

---

### Phase 4 — Mini OpenClaw-style Agent

| Lesson | Topic | What You Build |
|---|---|---|
| 13 | Skill System | Add a simple skill system using folders and `SKILL.md` files |
| 14 | FastAPI Backend | Expose the agent through API endpoints |
| 15 | Streamlit UI | Build a simple chat UI with tool call timeline and approval flow |
| 16 | Long-term Memory | Extract and store useful memories from conversations |
| 17 | MCP Basics | Optionally expose tools through a basic MCP server |
| 18 | Docker Setup | Run the app and services with Docker Compose |
| 19 | Final Project | Combine chat, memory, RAG, tools, skills, API, and UI into a complete mini agent |

---

## Project Milestones

### Milestone 1 — Basic LLM Assistant

After Lessons 00–04, you will have:

- A clean Python project structure
- Environment and config management
- A working LLM API client
- Basic prompting
- Conversation memory
- Structured JSON output

### Milestone 2 — RAG Assistant

After Lessons 05–08, you will have:

- Embedding generation
- Vector search with Qdrant
- Document loading and chunking
- A basic RAG pipeline
- RAG evaluation logs

### Milestone 3 — Tool-Using Agent

After Lessons 09–12, you will have:

- Tool calling
- A simple agent loop
- LangChain components
- LangGraph workflow routing
- Tool execution and state management

### Milestone 4 — Mini Personal AI Agent

After Lessons 13–19, you will have:

- Skill system
- Long-term memory
- FastAPI backend
- Streamlit UI
- Optional MCP server
- Dockerized app
- Final Mini OpenClaw-style assistant