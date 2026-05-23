import os
import sys

# Thêm thư mục root vào sys.path để có thể import từ src
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from rich.console import Console
from rich.panel import Panel

from src.llm.openai_client import OpenAIClient, build_messages

console = Console()

def run_temperature_experiment():
    client = OpenAIClient()
    
    prompt = "Write a creative 2-sentence story about a robotic cat."
    messages = build_messages(prompt)
    
    console.print("\n[bold cyan]=== EXPERIMENT 1: TEMPERATURE ===[/bold cyan]")
    console.print(f"Prompt: [yellow]{prompt}[/yellow]\n")
    
    for temp in [0.0, 1.0, 2.0]:
        console.print(f"[bold green]--- Temperature: {temp} ---[/bold green]")
        # Chạy 2 lần cho mỗi mức temp để thấy độ ổn định/thay đổi
        for i in range(2):
            try:
                response = client.chat(messages=messages, temperature=temp, max_tokens=100)
                console.print(f"[Run {i+1}] {response.content}")
            except Exception as e:
                console.print(f"[Run {i+1}] [red]Error or output too garbled: {e}[/red]")
        console.print()

def run_stop_sequence_experiment():
    client = OpenAIClient()
    
    prompt = "List 5 programming languages. Output format: \n1. [Name]\n2. [Name]\n..."
    messages = build_messages(prompt)
    
    console.print("\n[bold cyan]=== EXPERIMENT 2: STOP SEQUENCE ===[/bold cyan]")
    console.print(f"Prompt: [yellow]{prompt}[/yellow]")
    
    # Run normally
    console.print("\n[bold green]--- Normal Run ---[/bold green]")
    resp_normal = client.chat(messages=messages, max_tokens=100)
    console.print(resp_normal.content)
    
    # Run with stop sequence
    console.print("\n[bold green]--- Run with stop=['3.'] ---[/bold green]")
    resp_stop = client.chat(messages=messages, stop=["3."], max_tokens=100)
    console.print(resp_stop.content)
    console.print("[dim italic](Notice how the output stops completely the moment it tries to generate '3.')[/dim italic]\n")


def run_frequency_penalty_experiment():
    client = OpenAIClient()
    
    prompt = "Write a paragraph explaining water. Repeat the word 'water' as many times as possible."
    messages = build_messages(prompt)
    
    console.print("\n[bold cyan]=== EXPERIMENT 3: FREQUENCY PENALTY ===[/bold cyan]")
    console.print(f"Prompt: [yellow]{prompt}[/yellow]\n")
    
    console.print("[bold green]--- Penalty: 0.0 (Normal) ---[/bold green]")
    resp_0 = client.chat(messages=messages, frequency_penalty=0.0, max_tokens=100)
    console.print(resp_0.content)
    
    console.print("\n[bold green]--- Penalty: 2.0 (High penalty for repetition) ---[/bold green]")
    resp_2 = client.chat(messages=messages, frequency_penalty=2.0, max_tokens=100)
    console.print(resp_2.content)
    console.print()


if __name__ == "__main__":
    console.print(Panel.fit("[bold blue]Lesson 03: Generation Parameters Experiments[/bold blue]"))
    
    run_temperature_experiment()
    run_stop_sequence_experiment()
    run_frequency_penalty_experiment()
