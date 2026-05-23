# Lesson 01: Your First LLM API Call

## Goals
By the end of this lesson, you will:
- Understand how to communicate with an LLM via API.
- Grasp the concept of `message roles` (system, user, assistant).
- Understand key parameters: `token` and `temperature`.
- Successfully call the API using LangChain and receive an AI response.

## Concept
1. **API (Application Programming Interface)**: The window for your code to communicate with an AI model running in the cloud (or locally).
2. **Message Roles**:
   - `system`: Sets the context, personality, or rules for the AI.
   - `user`: The question or request from you.
   - `assistant`: The AI's response.
3. **Token**: The basic unit of text that an LLM understands (not necessarily a word, could be syllables or characters). API pricing is usually based on tokens.
4. **Temperature**: A parameter controlling the AI's "creativity".
   - `0.0`: Extremely consistent and logical, less hallucination (good for coding/logic).
   - `0.7 - 1.0`: Creative, diverse (good for writing/storytelling).

## Mental model
`User Input` -> `Message List [System, User]` -> `LLM API` -> `Assistant Message`

## Code

We will use LangChain because it standardizes communication across different LLMs.

Create a file named `01_basic_llm.py` in the root of the project:

```python
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_openai import ChatOpenAI
from src.config import settings

# 1. Initialize the model using our config
llm = ChatOpenAI(
    api_key=settings.openai_api_key or "not-needed",
    base_url=settings.openai_base_url,
    model=settings.openai_model,
    temperature=0.7 # Creativity level
)

# 2. Prepare the message list
messages = [
    SystemMessage(content="You are a friendly AI teacher. Explain complex concepts in the simplest way possible."),
    HumanMessage(content="What is an LLM?")
]

# 3. Call the API and print the result
print(f"Sending request to {settings.openai_model}...")
response = llm.invoke(messages)

print("\n--- RESULT ---")
print(response.content)
```

## Common bugs
- `AuthenticationError`: Wrong API Key. Check your `.env` file.
- `ConnectionError`: If you configured `OPENAI_BASE_URL` to point locally but forgot to start your local server (Ollama/LM Studio).

## Checkpoint
- You have successfully created `01_basic_llm.py`.
- Running `python 01_basic_llm.py` gives a successful AI response.
- The output displays clearly in the terminal.

## Next lesson
Lesson 02: Basic Prompt Engineering.
