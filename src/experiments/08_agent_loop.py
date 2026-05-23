import os
import sys
import json
import time

# Thêm thư mục root vào sys.path để có thể import từ src
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

from rich.console import Console
from rich.panel import Panel

from src.llm.openai_client import OpenAIClient

console = Console()


# 1. Định nghĩa các hàm Python giả lập (Tools)
def get_weather(location: str) -> str:
    """Trả về thời tiết giả lập cho một địa điểm."""
    location_lower = location.lower()
    if "hanoi" in location_lower or "hà nội" in location_lower:
        return "Nắng đẹp, 32 độ C"
    elif "hcm" in location_lower or "hồ chí minh" in location_lower:
        return "Mưa rào, 26 độ C"
    else:
        return "Nhiệt độ 28 độ C, trời nhiều mây"

def get_stock_price(symbol: str) -> str:
    """Trả về giá cổ phiếu giả lập."""
    symbol_upper = symbol.upper()
    if symbol_upper == "AAPL":
        return "150.25 USD"
    elif symbol_upper == "TSLA":
        return "200.50 USD"
    elif symbol_upper == "GOOGL":
        return "2800.00 USD"
    else:
        return "Không tìm thấy mã cổ phiếu này."

# Mapping tên hàm (chuỗi) sang function thật trong Python
AVAILABLE_FUNCTIONS = {
    "get_weather": get_weather,
    "get_stock_price": get_stock_price
}

# 2. Schema cho Tools
TOOLS_SCHEMA = [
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
                        "description": "Tên thành phố, ví dụ: 'Hanoi', 'Ho Chi Minh'"
                    }
                },
                "required": ["location"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_stock_price",
            "description": "Lấy giá cổ phiếu hiện tại của một công ty dựa vào mã chứng khoán (symbol).",
            "parameters": {
                "type": "object",
                "properties": {
                    "symbol": {
                        "type": "string",
                        "description": "Mã chứng khoán, ví dụ: 'AAPL', 'TSLA', 'GOOGL'"
                    }
                },
                "required": ["symbol"]
            }
        }
    }
]

def run_agent_loop_experiment():
    client = OpenAIClient()
    
    console.print("\n[bold cyan]=== EXPERIMENT: THE AGENT LOOP ===[/bold cyan]")
    
    # User hỏi một câu phức tạp cần tới 2 tools
    user_prompt = "Thời tiết ở Hà Nội hôm nay thế nào? Và giá cổ phiếu của Apple (AAPL) đang là bao nhiêu?"
    console.print(f"[bold yellow]User:[/bold yellow] {user_prompt}\n")
    
    messages = [
        {"role": "system", "content": "You are a helpful AI assistant. Use the provided tools when necessary to answer the user's questions accurately."},
        {"role": "user", "content": user_prompt}
    ]
    
    # Bắt đầu vòng lặp (The Agent Loop)
    iteration = 1
    
    while True:
        console.print(f"[dim]-- Iteration {iteration} --[/dim]")
        
        # Bước 1: Gửi request tới LLM
        response = client.chat(messages=messages, tools=TOOLS_SCHEMA, temperature=0.0)
        
        # Bước 2: Kiểm tra xem LLM có muốn gọi tool không
        if response.tool_calls:
            # LLM muốn gọi tool
            console.print(f"[bold magenta]LLM decided to call {len(response.tool_calls)} tool(s).[/bold magenta]")
            
            # Phải đưa message của assistant (chứa tool_calls) vào lịch sử
            assistant_message = {
                "role": "assistant",
                "content": response.content,
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments
                        }
                    } for tc in response.tool_calls
                ]
            }
            messages.append(assistant_message)
            
            # Duyệt qua từng tool call và thực thi
            for tool_call in response.tool_calls:
                func_name = tool_call.function.name
                func_args = json.loads(tool_call.function.arguments)
                
                console.print(f"  [bold blue]-> Executing:[/bold blue] {func_name}({func_args})")
                
                # Chạy hàm thực tế
                if func_name in AVAILABLE_FUNCTIONS:
                    func_to_call = AVAILABLE_FUNCTIONS[func_name]
                    # unpack dictionary thành keyword arguments
                    function_result = str(func_to_call(**func_args)) 
                else:
                    function_result = f"Error: Tool {func_name} not found."
                    
                console.print(f"  [bold green]-> Result:[/bold green] {function_result}")
                
                # Push kết quả của hàm vào lịch sử chat
                tool_message = {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": func_name,
                    "content": function_result
                }
                messages.append(tool_message)
                
            # Tăng biến đếm và quay lại đầu vòng lặp `while`
            iteration += 1
            time.sleep(1) # Nghỉ 1s cho dễ nhìn log
            
        else:
            # Nếu LLM không nhả tool_calls, nghĩa là nó đã có đủ thông tin để trả lời
            # -> KẾT THÚC VÒNG LẶP
            console.print(f"\n[bold cyan]Final Answer:[/bold cyan] {response.content}")
            break


if __name__ == "__main__":
    console.print(Panel.fit("[bold blue]Lesson 08: The Agent Loop[/bold blue]"))
    run_agent_loop_experiment()
