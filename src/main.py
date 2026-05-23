import sys

from rich.console import Console
from rich.panel import Panel

from src.llm.openai_client import OpenAIClient
from src.agent.system_prompt import SYSTEM_PROMPT
from src.agent.memory import ChatMemory

console = Console()


def run_agent():
    console.print(Panel.fit("[bold blue]Mini LLM Engineer Agent[/bold blue]\nType 'exit' or 'quit' to stop."))
    
    try:
        llm = OpenAIClient()
        memory = ChatMemory(system_prompt=SYSTEM_PROMPT, max_messages=10)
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
                
            # Add user message to memory
            memory.add_user_message(user_input)
            
            # Get the full message history to send to the LLM
            messages = memory.get_messages()
            
            with console.status("[bold yellow]Thinking...[/bold yellow]"):
                response = llm.chat(messages=messages, temperature=0.7)
            
            # Add the assistant's reply to memory
            memory.add_assistant_message(response.content)
            
            console.print("\n[bold cyan]Assistant:[/bold cyan]")
            console.print(response.content)

            console.print("\n[bold magenta]Metadata:[/bold magenta]")
            console.print(f"Model: {response.model} | Latency: {response.latency_ms} ms | Tokens: {response.usage.total_tokens if response.usage else 'N/A'}")
            
        except Exception as e:
            console.print(f"[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    run_agent()