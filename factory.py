import os

from clients.base import BaseLLMClient
from clients.anthropic_client import AnthropicClient
from clients.openai_client import OpenAIClient
from schemas import ModelConfig

PROVIDERS = {
    "anthropic": (AnthropicClient, "ANTHROPIC_API_KEY"),
    "openai": (OpenAIClient, "OPENAI_API_KEY"),
}


def create_client(provider: str, config: ModelConfig) -> BaseLLMClient:
    if provider not in PROVIDERS:
        raise ValueError(f"Proveedor desconocido: {provider}. Оpciones: {list(PROVIDERS)}")

    cliente_clase, env_var = PROVIDERS[provider]

    if not os.getenv(env_var):
        raise ValueError(f"Falta la variable {env_var} en el archivo .env")

    return cliente_clase(config)