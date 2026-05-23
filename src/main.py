import os
import sys

# Thêm thư mục root vào sys.path để có thể import từ src
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Đảm bảo in ra tiếng Việt không bị lỗi encoding trên Windows
if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

from src.llm.openai_client import OpenAIClient
from src.agent import Agent, ToolRegistry

console = Console()

# 1. Định nghĩa các tool cơ bản cho MiniClaw
def get_weather(location: str) -> str:
    """Trả về thời tiết giả lập cho một địa điểm."""
    location_lower = location.lower()
    if "hanoi" in location_lower or "hà nội" in location_lower:
        return "Nắng đẹp, 32 độ C"
    elif "hcm" in location_lower or "hồ chí minh" in location_lower:
        return "Mưa rào, 26 độ C"
    else:
        return "Nhiệt độ 28 độ C, trời nhiều mây"

get_weather_schema = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Lấy thông tin thời tiết hiện tại của một địa điểm cụ thể.",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "Tên thành phố, ví dụ: 'Hanoi', 'Ho Chi Minh'"
                }
            },
            "required": ["location"]
        }
    }
}

def setup_agent() -> Agent:
    """Hàm khởi tạo Agent với đầy đủ đồ chơi (Client, Tools)."""
    # Khởi tạo OpenAI Client
    client = OpenAIClient()
    
    # Đăng ký Tools
    registry = ToolRegistry()
    registry.register(name="get_weather", func=get_weather, schema=get_weather_schema)
    
    # Khởi tạo Agent
    agent = Agent(llm_client=client, tool_registry=registry)
    return agent

def run_agent():
    console.print(Panel.fit(
        "[bold cyan]Chào mừng bạn đến với MiniClaw Agent![/bold cyan]\n"
        "Gõ [bold red]'q'[/bold red] hoặc [bold red]'quit'[/bold red] để thoát.\n"
        "Bây giờ MiniClaw đã có khả năng gọi tool tự động!",
        title="MiniClaw v1.0",
        border_style="cyan"
    ))
    
    # Khởi tạo Agent
    try:
        agent = setup_agent()
    except Exception as e:
        console.print(f"[bold red]Lỗi khởi tạo Agent:[/bold red] {e}")
        return

    # Vòng lặp chat vô tận cho đến khi user gõ 'q'
    while True:
        try:
            user_input = console.input("\n[bold yellow]Bạn:[/bold yellow] ")
            
            if user_input.lower() in ['q', 'quit', 'exit']:
                console.print("[bold green]Tạm biệt! Hẹn gặp lại.[/bold green]")
                break
                
            if not user_input.strip():
                continue
            
            # Giao toàn bộ việc xử lý (bao gồm Agent Loop & Tools) cho Agent
            with console.status("[bold blue]MiniClaw đang suy nghĩ và hành động...[/bold blue]"):
                response = agent.run(user_input)
            
            # In câu trả lời
            console.print("\n[bold cyan]MiniClaw:[/bold cyan]")
            console.print(Markdown(response))
            
        except KeyboardInterrupt:
            console.print("\n[bold green]Tạm biệt! Hẹn gặp lại.[/bold green]")
            break
        except Exception as e:
            console.print(f"\n[bold red]Đã có lỗi xảy ra:[/bold red] {e}")

if __name__ == "__main__":
    run_agent()