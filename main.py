import asyncio
from dotenv import load_dotenv

from factory import create_client
from schemas import ChatMessage, ModelConfig

load_dotenv()

PROVEEDOR = "openai"          # cambiá a "openai" y funciona igual
MODELO = "gpt-oss:20b"     # para openai: "gpt-4o-mini"


async def main():
    config = ModelConfig(model=MODELO, temperature=0.7, max_tokens=300)
    cliente = create_client(PROVEEDOR, config)

    messages = [ChatMessage(role="user", content="¿Qué es la entropía?")]

    print("=== Respuesta normal ===")
    respuesta = await cliente.generate(messages)
    print(respuesta.text)

    print("\n=== Streaming ===")
    async for fragmento in cliente.stream(messages):
        print(fragmento, end="", flush=True)
    print()


if __name__ == "__main__":
    asyncio.run(main())