from rich import print
from src.llm.openai_client import OpenAIClient, build_messages

def run_agent() -> None:
    print("[bold green]Mini LLM Engineer - Lesson 02[/bold green]")

    user_message = input("Ask something: ")

    llm = OpenAIClient()

    messages = build_messages(
        user_message=user_message,
        system_message="You are a friendly AI tutor. Explain concepts clearly and simply.",
    )

    response = llm.chat(
        messages=messages,
        temperature=0.7,
    )

    print("\n[bold cyan]Assistant:[/bold cyan]")
    print(response.content)

    print("\n[bold magenta]Metadata:[/bold magenta]")
    print(f"Model: {response.model}")
    print(f"Latency: {response.latency_ms} ms")

    if response.usage:
        print("Token usage:")
        print(response.usage)

if __name__ == "__main__":
    run_agent()