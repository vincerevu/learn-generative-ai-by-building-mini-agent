import sys

from rich.console import Console
from rich.panel import Panel

from src.llm.openai_client import OpenAIClient, build_messages
from src.agent.system_prompt import SYSTEM_PROMPT

console = Console()


def run_agent():
    console.print(Panel.fit("[bold blue]Mini LLM Engineer Agent[/bold blue]\nType 'exit' or 'quit' to stop."))
    
    try:
        llm = OpenAIClient()
    except Exception as e:
        console.print(f"[bold red]Initialization Error:[/bold red] {e}")
        sys.exit(1)
        
    while True:
        try:
            user_input = console.input("\n[bold green]You:[/bold green] ")
            
            if user_input.lower() in ["exit", "quit"]:
                console.print("[bold yellow]Goodbye![/bold yellow]")
                break
                
            if not user_input.strip():
                continue
                
            messages = build_messages(user_input, system_message=SYSTEM_PROMPT)
            
            with console.status("[bold yellow]Thinking...[/bold yellow]"):
                response = llm.chat(messages=messages, temperature=0.7)
            
            console.print("\n[bold cyan]Assistant:[/bold cyan]")
            console.print(response.content)

            console.print("\n[bold magenta]Metadata:[/bold magenta]")
            console.print(f"Model: {response.model} | Latency: {response.latency_ms} ms")
            
        except Exception as e:
            console.print(f"[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    run_agent()