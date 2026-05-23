import os
import time
from dataclasses import dataclass
from typing import Any

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


@dataclass
class LLMResponse:
    content: str
    model: str
    latency_ms: float
    usage: dict[str, Any] | None = None


class OpenAIClient:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.base_url = os.getenv("OPENAI_BASE_URL")

        if not self.api_key:
            raise ValueError("Missing OPENAI_API_KEY. Please add it to your .env file.")

        self.client = OpenAI(api_key=self.api_key, base_url=self.base_url)

    def chat(
        self,
        messages: list[dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int | None = None,
        top_p: float = 1.0,
        frequency_penalty: float = 0.0,
        presence_penalty: float = 0.0,
        stop: list[str] | str | None = None,
    ) -> LLMResponse:
        start_time = time.time()

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            top_p=top_p,
            frequency_penalty=frequency_penalty,
            presence_penalty=presence_penalty,
            stop=stop,
        )

        end_time = time.time()
        latency_ms = round((end_time - start_time) * 1000, 2)

        usage = None
        if response.usage:
            usage = response.usage.model_dump()

        return LLMResponse(
            content=response.choices[0].message.content or "",
            model=response.model,
            latency_ms=latency_ms,
            usage=usage,
        )


def build_messages(
    user_message: str,
    system_message: str = "You are a helpful AI assistant.",
) -> list[dict[str, str]]:
    return [
        {"role": "system", "content": system_message},
        {"role": "user", "content": user_message},
    ]
