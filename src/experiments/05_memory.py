import os
import sys

# Thêm thư mục root vào sys.path để có thể import từ src
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

from rich.console import Console
from rich.panel import Panel

from src.llm.openai_client import OpenAIClient
from src.agent.memory import ChatMemory

console = Console()

def run_memory_experiment():
    client = OpenAIClient()
    memory = ChatMemory(system_prompt="You are a helpful assistant.", max_messages=10)
    
    console.print("\n[bold cyan]=== EXPERIMENT: CHAT MEMORY ===[/bold cyan]")
    
    # Turn 1
    user_msg_1 = "Hi, my name is Alice and my favorite color is blue."
    console.print(f"\n[bold yellow]User:[/bold yellow] {user_msg_1}")
    
    memory.add_user_message(user_msg_1)
    messages = memory.get_messages()
    
    resp_1 = client.chat(messages=messages, temperature=0.7)
    memory.add_assistant_message(resp_1.content)
    
    console.print(f"[bold green]Assistant:[/bold green] {resp_1.content}")
    
    # Turn 2
    user_msg_2 = "What is my name and my favorite color?"
    console.print(f"\n[bold yellow]User:[/bold yellow] {user_msg_2}")
    
    memory.add_user_message(user_msg_2)
    messages = memory.get_messages()
    
    resp_2 = client.chat(messages=messages, temperature=0.7)
    memory.add_assistant_message(resp_2.content)
    
    console.print(f"[bold green]Assistant:[/bold green] {resp_2.content}")
    
    # Turn 3 - Let's test the window limits
    console.print("\n[bold magenta]--- Testing Sliding Window ---[/bold magenta]")
    console.print("[dim italic]Adding 10 junk messages to overflow the memory...[/dim italic]")
    for i in range(10):
        memory.add_user_message(f"Junk message {i}")
        memory.add_assistant_message(f"Junk reply {i}")
        
    user_msg_3 = "Do you still remember my name?"
    console.print(f"\n[bold yellow]User:[/bold yellow] {user_msg_3}")
    
    memory.add_user_message(user_msg_3)
    messages = memory.get_messages()
    
    resp_3 = client.chat(messages=messages, temperature=0.7)
    memory.add_assistant_message(resp_3.content)
    
    console.print(f"[bold green]Assistant:[/bold green] {resp_3.content}")
    console.print("[dim italic](If the assistant forgot your name, the sliding window is working!)[/dim italic]\n")


if __name__ == "__main__":
    console.print(Panel.fit("[bold blue]Lesson 05: Chat Memory Experiments[/bold blue]"))
    run_memory_experiment()
