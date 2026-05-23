from typing import Any, Callable

class ToolRegistry:
    """Quản lý các công cụ (tools) mà Agent có thể sử dụng."""
    
    def __init__(self):
        self.functions: dict[str, Callable] = {}
        self.schemas: list[dict[str, Any]] = []
        
    def register(self, name: str, func: Callable, schema: dict[str, Any]):
        """
        Đăng ký một công cụ mới.
        
        Args:
            name: Tên công cụ (phải khớp với tên trong schema)
            func: Hàm Python thực thi công việc
            schema: JSON schema mô tả công cụ cho OpenAI
        """
        self.functions[name] = func
        self.schemas.append(schema)
        
    def execute(self, name: str, arguments: dict[str, Any]) -> str:
        """Thực thi một công cụ đã đăng ký và trả về kết quả dưới dạng chuỗi."""
        if name not in self.functions:
            return f"Error: Tool '{name}' not found."
            
        try:
            func = self.functions[name]
            # unpack dictionary arguments vào parameters của hàm
            result = func(**arguments)
            return str(result)
        except Exception as e:
            return f"Error executing tool '{name}': {str(e)}"
            
    def get_schemas(self) -> list[dict[str, Any]] | None:
        """Trả về danh sách các schema để gửi cho OpenAI."""
        if not self.schemas:
            return None
        return self.schemas
