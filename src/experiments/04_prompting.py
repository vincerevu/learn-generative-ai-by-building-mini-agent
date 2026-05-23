import os
import sys

# Thêm thư mục root vào sys.path để có thể import từ src
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

from rich.console import Console
from rich.panel import Panel

from src.llm.openai_client import OpenAIClient
from src.agent.system_prompt import SYSTEM_PROMPT

console = Console()

def run_zero_vs_few_shot():
    client = OpenAIClient()
    
    console.print("\n[bold cyan]=== EXPERIMENT 1: ZERO-SHOT VS FEW-SHOT ===[/bold cyan]")
    
    # ZERO-SHOT
    zero_shot_prompt = "Trích xuất tên và tuổi từ câu sau thành JSON: Anh Bình năm nay 45 tuổi."
    console.print(f"[bold yellow]Zero-shot Prompt:[/bold yellow] {zero_shot_prompt}")
    
    messages = [{"role": "user", "content": zero_shot_prompt}]
    resp_zero = client.chat(messages=messages, temperature=0.0)
    console.print("[bold green]--- Zero-shot Output ---[/bold green]")
    console.print(resp_zero.content)
    
    # FEW-SHOT
    few_shot_prompt = """Trích xuất thông tin từ đoạn văn sau thành format JSON.
Ví dụ 1:
Input: "Anh Nguyễn Văn A năm nay 30 tuổi, đang làm kỹ sư."
Output: {"name": "Nguyễn Văn A", "age": 30}

Ví dụ 2:
Input: "Chị Lê Thị B 25 tuổi, làm kế toán."
Output: {"name": "Lê Thị B", "age": 25}

Ví dụ 3:
Input: "Anh Bình năm nay 45 tuổi."
Output:"""
    console.print(f"\n[bold yellow]Few-shot Prompt:[/bold yellow] \n{few_shot_prompt}")
    
    messages = [{"role": "user", "content": few_shot_prompt}]
    resp_few = client.chat(messages=messages, temperature=0.0)
    console.print("[bold green]--- Few-shot Output ---[/bold green]")
    console.print(resp_few.content)


def run_chain_of_thought():
    client = OpenAIClient()
    
    console.print("\n[bold cyan]=== EXPERIMENT 2: CHAIN OF THOUGHT (CoT) ===[/bold cyan]")
    
    # ZERO-SHOT MATH
    prompt_zero = "Hôm nay tôi có 5 quả táo. Tôi ăn 2 quả, mua thêm 3 quả, rồi chia đôi cho bạn tôi. Hỏi tôi còn mấy quả?"
    console.print(f"[bold yellow]Zero-shot Prompt:[/bold yellow] {prompt_zero}")
    messages = [{"role": "user", "content": prompt_zero}]
    resp_zero = client.chat(messages=messages, temperature=0.0)
    console.print("[bold green]--- Zero-shot Output ---[/bold green]")
    console.print(resp_zero.content)
    
    # COT
    prompt_cot = "Hôm nay tôi có 5 quả táo. Tôi ăn 2 quả, mua thêm 3 quả, rồi chia đôi cho bạn tôi. Hỏi tôi còn mấy quả? Hãy suy nghĩ từng bước một."
    console.print(f"\n[bold yellow]CoT Prompt:[/bold yellow] {prompt_cot}")
    messages = [{"role": "user", "content": prompt_cot}]
    resp_cot = client.chat(messages=messages, temperature=0.0)
    console.print("[bold green]--- CoT Output ---[/bold green]")
    console.print(resp_cot.content)


def test_system_prompt():
    client = OpenAIClient()
    
    console.print("\n[bold cyan]=== EXPERIMENT 3: MINICLAW SYSTEM PROMPT ===[/bold cyan]")
    
    user_prompt = "Tell me how to write a Python hello world script. Don't use markdown."
    console.print(f"[bold yellow]User Prompt:[/bold yellow] {user_prompt}")
    
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt}
    ]
    
    resp = client.chat(messages=messages, temperature=0.7)
    console.print("[bold green]--- MiniClaw Output ---[/bold green]")
    console.print(resp.content)
    console.print("[dim italic](Notice how the system prompt's rule 'Use Markdown extensively' might conflict with the user's 'Don't use markdown'. Often, the user message overrides the system message in smaller models.)[/dim italic]\n")


if __name__ == "__main__":
    console.print(Panel.fit("[bold blue]Lesson 04: Prompt Engineering Experiments[/bold blue]"))
    
    run_zero_vs_few_shot()
    run_chain_of_thought()
    test_system_prompt()
