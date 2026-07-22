import os
from typing import AsyncIterator

from openai import AsyncOpenAI

from clients.base import BaseLLMClient
from schemas import ChatMessage, ModelConfig, ModelResponse


class OpenAIClient(BaseLLMClient):
    def __init__(self, config: ModelConfig):
        self.config = config
        self.client = AsyncOpenAI(
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("OPENAI_BASE_URL") or None,
)

    def _payload(self, messages: list[ChatMessage]) -> dict:
        return {
            "model": self.config.model,
            "max_tokens": self.config.max_tokens,
            "temperature": self.config.temperature,
            "messages": [m.model_dump() for m in messages],
        }

    async def generate(self, messages: list[ChatMessage]) -> ModelResponse:
        try:
            resp = await self.client.chat.completions.create(**self._payload(messages))
            return ModelResponse(text=resp.choices[0].message.content, provider="openai")
        except Exception as e:
            return ModelResponse(text=f"[Error OpenAI] {e}", provider="openai")

    async def stream(self, messages: list[ChatMessage]) -> AsyncIterator[str]:
        try:
            s = await self.client.chat.completions.create(**self._payload(messages), stream=True)
            async for chunk in s:
                fragmento = chunk.choices[0].delta.content
                if fragmento:
                    yield fragmento
        except Exception as e:
            yield f"[Error OpenAI] {e}"