import json
from typing import Any
from src.llm.openai_client import OpenAIClient
from src.agent.memory import ChatMemory
from src.agent.system_prompt import SYSTEM_PROMPT
from src.agent.tools import ToolRegistry

class Agent:
    """Class lõi đóng gói toàn bộ logic của MiniClaw Agent."""
    
    def __init__(
        self,
        llm_client: OpenAIClient,
        tool_registry: ToolRegistry | None = None,
        max_memory_messages: int = 10,
        max_iterations: int = 5
    ):
        self.llm = llm_client
        self.tool_registry = tool_registry or ToolRegistry()
        self.memory = ChatMemory(max_messages=max_memory_messages, system_prompt=SYSTEM_PROMPT)
        self.max_iterations = max_iterations

    def run(self, user_message: str) -> str:
        """
        Khởi chạy Vòng lặp Tác tử (The Agent Loop) để trả lời câu hỏi của user.
        
        Args:
            user_message: Câu hỏi từ người dùng
        Returns:
            Câu trả lời cuối cùng của Agent
        """
        # Thêm câu hỏi của user vào bộ nhớ
        self.memory.add_user_message(user_message)
        
        iteration = 1
        
        while iteration <= self.max_iterations:
            # Bước 1: Gửi request tới LLM
            # Lấy toàn bộ lịch sử chat hiện tại
            messages = self.memory.get_messages()
            # Lấy danh sách tools
            tools = self.tool_registry.get_schemas()
            
            # Gọi LLM (để temperature = 0.0 hoặc 0.7 tùy ý, mình để 0.5 cho cân bằng)
            response = self.llm.chat(messages=messages, tools=tools, temperature=0.5)
            
            # Bước 2: LLM muốn gọi tool
            if response.tool_calls:
                # Ghi lại hành động của LLM vào bộ nhớ
                assistant_msg = {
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
                self.memory.add_raw_message(assistant_msg)
                
                # Thực thi TẤT CẢ các tool mà LLM yêu cầu
                for tool_call in response.tool_calls:
                    func_name = tool_call.function.name
                    func_args = json.loads(tool_call.function.arguments)
                    
                    # Chạy hàm thực tế qua ToolRegistry
                    result_str = self.tool_registry.execute(func_name, func_args)
                    
                    # Ghi kết quả vào bộ nhớ
                    tool_msg = {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": func_name,
                        "content": result_str
                    }
                    self.memory.add_raw_message(tool_msg)
                    
                # Tăng số vòng lặp và tiếp tục hỏi lại LLM
                iteration += 1
                
            else:
                # Bước 3: LLM đã có đủ thông tin, không gọi tool nữa
                final_answer = response.content or ""
                self.memory.add_assistant_message(final_answer)
                return final_answer
                
        # Nếu vòng lặp chạy quá số lần cho phép
        warning = "Cảnh báo: Agent đã vượt quá giới hạn suy nghĩ (Max Iterations). Tôi phải dừng lại ở đây."
        self.memory.add_assistant_message(warning)
        return warning
