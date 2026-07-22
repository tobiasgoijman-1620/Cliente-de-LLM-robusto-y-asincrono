from abc import ABC, abstractmethod
from typing import AsyncIterator

from schemas import ChatMessage, ModelResponse


class BaseLLMClient(ABC):
    """Contrato que todo cliente de LLM debe cumplir."""

    @abstractmethod
    async def generate(self, messages: list[ChatMessage]) -> ModelResponse:
        """Devuelve la respuesta completa de una sola vez."""
        ...

    @abstractmethod
    def stream(self, messages: list[ChatMessage]) -> AsyncIterator[str]:
        """Devuelve la respuesta de a fragmentos, a medida que llegan."""
        ...
