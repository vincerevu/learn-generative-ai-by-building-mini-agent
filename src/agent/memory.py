from typing import List, Dict

class ChatMemory:
    """
    A simple Sliding Window Memory that keeps track of the conversation history.
    It retains the system prompt and the last N messages to prevent context window overflow.
    """
    def __init__(self, system_prompt: str = "", max_messages: int = 10):
        self.system_prompt = system_prompt
        self.max_messages = max_messages
        # We store messages as a list of dicts: [{"role": "user", "content": "..."}, ...]
        self.history: List[Dict[str, str]] = []

    def add_user_message(self, content: str):
        self.history.append({"role": "user", "content": content})
        self._trim_history()

    def add_assistant_message(self, content: str):
        self.history.append({"role": "assistant", "content": content})
        self._trim_history()

    def _trim_history(self):
        """
        Ensures the history list does not exceed max_messages.
        If it does, we remove the oldest messages (from the beginning of the list).
        """
        if len(self.history) > self.max_messages:
            # Keep only the last max_messages
            self.history = self.history[-self.max_messages:]

    def get_messages(self) -> List[Dict[str, str]]:
        """
        Returns the full list of messages formatted for the LLM API, 
        including the system prompt at the very beginning.
        """
        messages = []
        if self.system_prompt:
            messages.append({"role": "system", "content": self.system_prompt})
            
        messages.extend(self.history)
        return messages

    def clear(self):
        """Clears the chat history (but keeps the system prompt)."""
        self.history = []
