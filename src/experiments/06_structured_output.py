import os
import sys
import json

# Thêm thư mục root vào sys.path để có thể import từ src
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

from rich.console import Console
from rich.panel import Panel

from src.llm.openai_client import OpenAIClient

console = Console()

def run_structured_output_experiment():
    client = OpenAIClient()
    
    console.print("\n[bold cyan]=== EXPERIMENT: STRUCTURED OUTPUT (JSON) ===[/bold cyan]")
    
    # Text review cần được bóc tách
    restaurant_review = """
    Hôm qua tôi có ghé quán Phở 10 Lý Quốc Sư. Bát phở bò tái nạm ở đây rất ngon, 
    nước dùng thanh, giá là 65,000 VND. Mình gọi thêm một đĩa quẩy nóng giá 10,000 VND nữa. 
    Nhân viên thân thiện, không gian sạch sẽ. Chắc chắn sẽ quay lại!
    """
    
    console.print(f"[bold yellow]Raw Input:[/bold yellow]\n{restaurant_review}")
    
    # Prompt ép LLM trả về JSON
    prompt = f"""
    Bạn là một trợ lý trích xuất dữ liệu. 
    Hãy đọc đoạn review nhà hàng sau đây và trích xuất tất cả các món ăn được nhắc đến.
    
    Yêu cầu:
    1. Chỉ trả về một mảng JSON (JSON array) hợp lệ.
    2. Mỗi phần tử trong mảng là một object chứa:
       - "dish_name" (string): Tên món ăn.
       - "price" (int): Giá tiền (chỉ lấy số, không lấy chữ VND).
       - "category" (string): Phân loại ("main_course" hoặc "side_dish").
    3. TUYỆT ĐỐI KHÔNG giải thích gì thêm. KHÔNG bọc trong markdown ```json.
    
    Đoạn review:
    {restaurant_review}
    """
    
    console.print("\n[bold blue]Sending request to LLM...[/bold blue]")
    messages = [{"role": "user", "content": prompt}]
    
    # Ở một số model/API xịn (như OpenAI), bạn có thể thêm:
    # response = client.client.chat.completions.create(..., response_format={"type": "json_object"})
    # Nhưng vì chúng ta đang dùng FreeModel API (có thể không support hoàn hảo cờ này),
    # nên ta sẽ dùng Prompting strict (Ép format bằng Prompt) như trên.
    
    resp = client.chat(messages=messages, temperature=0.0)
    
    json_string = resp.content.strip()
    
    # Xóa markdown tick nếu model lỡ in ra (fallback)
    if json_string.startswith("```json"):
        json_string = json_string[7:]
    if json_string.endswith("```"):
        json_string = json_string[:-3]
    json_string = json_string.strip()
    
    console.print("\n[bold yellow]Raw LLM Output (String):[/bold yellow]")
    console.print(json_string)
    
    # Parse JSON thành Python Object
    console.print("\n[bold magenta]--- Parsing JSON ---[/bold magenta]")
    try:
        parsed_data = json.loads(json_string)
        
        console.print("[bold green]Success! Parsed Data Type:[/bold green]", type(parsed_data))
        
        # In ra từng món ăn một cách đẹp đẽ
        console.print("\n[bold green]Extracted Menu Items:[/bold green]")
        for item in parsed_data:
            console.print(f"- [cyan]{item.get('dish_name')}[/cyan]: [yellow]{item.get('price')} VND[/yellow] ([dim]{item.get('category')}[/dim])")
            
    except json.JSONDecodeError as e:
        console.print(f"[bold red]Failed to parse JSON![/bold red]")
        console.print(f"[red]Error:[/red] {e}")


if __name__ == "__main__":
    console.print(Panel.fit("[bold blue]Lesson 06: Structured Output Experiments[/bold blue]"))
    run_structured_output_experiment()
