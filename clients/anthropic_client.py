import os
from typing import AsyncIterator

from anthropic import AsyncAnthropic

from clients.base import BaseLLMClient
from schemas import ChatMessage, ModelConfig, ModelResponse


class AnthropicClient(BaseLLMClient):
    def __init__(self, config: ModelConfig):
        self.config = config
        self.client = AsyncAnthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    def _payload(self, messages: list[ChatMessage]) -> dict:
        return {
            "model": self.config.model,
            "max_tokens": self.config.max_tokens,
            "temperature": self.config.temperature,
            "messages": [m.model_dump() for m in messages],
        }

    async def generate(self, messages: list[ChatMessage]) -> ModelResponse:
        try:
            resp = await self.client.messages.create(**self._payload(messages))
            return ModelResponse(text=resp.content[0].text, provider="anthropic")
        except Exception as e:
            return ModelResponse(text=f"[Error Anthropic] {e}", provider="anthropic")

    async def stream(self, messages: list[ChatMessage]) -> AsyncIterator[str]:
        try:
            async with self.client.messages.stream(**self._payload(messages)) as s:
                async for fragmento in s.text_stream:
                    yield fragmento
        except Exception as e:
            yield f"[Error Anthropic] {e}"