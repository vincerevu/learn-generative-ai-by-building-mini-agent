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


# 1. Định nghĩa hàm Python thực tế (Công cụ của bạn)
def get_weather(location: str) -> str:
    """Trả về thời tiết giả lập cho một địa điểm."""
    # Trong thực tế, bạn sẽ gọi API của OpenWeatherMap hoặc AccuWeather ở đây
    location_lower = location.lower()
    if "hanoi" in location_lower or "hà nội" in location_lower:
        return "Nắng, 32 độ C"
    elif "hcm" in location_lower or "hồ chí minh" in location_lower or "saigon" in location_lower:
        return "Mưa rào, 26 độ C"
    else:
        return "Nhiệt độ 28 độ C, trời nhiều mây"


def run_tool_calling_experiment():
    client = OpenAIClient()
    
    console.print("\n[bold cyan]=== EXPERIMENT: TOOL CALLING (FUNCTION CALLING) ===[/bold cyan]")
    
    # 2. Định nghĩa Schema cho Tool
    tools = [
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "description": "Lấy thông tin thời tiết hiện tại của một địa điểm cụ thể.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "location": {
                            "type": "string",
                            "description": "Tên thành phố hoặc địa điểm, ví dụ: 'Hanoi', 'Ho Chi Minh'"
                        }
                    },
                    "required": ["location"]
                }
            }
        }
    ]
    
    # 3. User hỏi LLM
    user_prompt = "Thời tiết ở Hà Nội hôm nay thế nào?"
    console.print(f"[bold yellow]User:[/bold yellow] {user_prompt}")
    
    messages = [
        {"role": "system", "content": "You are a helpful assistant. Use the provided tools when necessary."},
        {"role": "user", "content": user_prompt}
    ]
    
    # Bước 1: Gửi câu hỏi kèm khai báo Tools
    console.print("\n[bold blue]1. Sending request to LLM with Tools Schema...[/bold blue]")
    resp_1 = client.chat(messages=messages, tools=tools, temperature=0.0)
    
    # Kiểm tra xem LLM có muốn gọi tool không
    if resp_1.tool_calls:
        tool_call = resp_1.tool_calls[0] # Lấy tool call đầu tiên
        func_name = tool_call.function.name
        func_args = json.loads(tool_call.function.arguments)
        
        console.print(f"[bold magenta]LLM Decided to Call Tool:[/bold magenta] {func_name}({func_args})")
        
        # Bước 2: Gọi hàm Python cục bộ (App của bạn chạy code)
        if func_name == "get_weather":
            console.print("[dim italic]Executing local Python function...[/dim italic]")
            function_result = get_weather(location=func_args.get("location"))
            console.print(f"[bold green]Function Result:[/bold green] {function_result}")
            
            # Bước 3: Gửi lại kết quả hàm cho LLM
            # Ta phải push tin nhắn phản hồi của LLM (chứa tool_calls) vào lịch sử
            # sau đó push thêm kết quả của hàm với role="tool"
            
            # LƯU Ý: Với OpenAI Python SDK, message trả về từ model có dạng ChatCompletionMessage
            # Để gửi lại, ta parse nó thành dictionary.
            assistant_message = {
                "role": "assistant",
                "content": resp_1.content, # Có thể là None
                "tool_calls": [
                    {
                        "id": tool_call.id,
                        "type": "function",
                        "function": {
                            "name": tool_call.function.name,
                            "arguments": tool_call.function.arguments
                        }
                    }
                ]
            }
            messages.append(assistant_message)
            
            tool_message = {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "name": func_name,
                "content": function_result
            }
            messages.append(tool_message)
            
            console.print("\n[bold blue]2. Sending function result back to LLM...[/bold blue]")
            resp_2 = client.chat(messages=messages, tools=tools, temperature=0.7)
            
            console.print(f"[bold cyan]Final Assistant Answer:[/bold cyan] {resp_2.content}")
        else:
            console.print(f"[bold red]Unknown function:[/bold red] {func_name}")
            
    else:
        # LLM không muốn gọi hàm
        console.print(f"[bold cyan]Assistant Answer:[/bold cyan] {resp_1.content}")


if __name__ == "__main__":
    console.print(Panel.fit("[bold blue]Lesson 07: Tool Calling Experiments[/bold blue]"))
    run_tool_calling_experiment()
