# Unified Async LLM Client

Cliente asíncrono unificado para modelos de lenguaje. Permite usar **OpenAI** o **Anthropic** bajo una misma interfaz, con soporte de respuesta completa y streaming, validación con Pydantic y manejo controlado de errores.

## Características

- **Intercambiabilidad**: se cambia de proveedor modificando una sola línea de configuración.
- **Asincronía**: todas las llamadas son no bloqueantes (`async/await`).
- **Streaming**: la respuesta se puede recibir token por token con generadores asíncronos.
- **Validación**: los datos de entrada y la configuración se validan con Pydantic.
- **Errores controlados**: una API key faltante o un fallo de red no rompen el programa.

## Estructura

```
llm-client/
├── schemas.py # Modelos Pydantic (ChatMessage, ModelConfig, ModelResponse)
├── clients/
...
```
│ ├── base.py # Clase abstracta BaseLLMClient (el contrato)
│ ├── anthropic_client.py # Cliente de Anthropic
│ └── openai_client.py # Cliente de OpenAI
├── factory.py # Selecciona e instancia el cliente según el proveedor
├── main.py # Script de prueba (modo normal y streaming)
├── .env.example # Plantilla de variables de entorno
└── requirements.txt # Dependencias
## Requisitos

- Python 3.12+

## Instalación

```bash
python3 -m venv venv
source venv/bin/activate        # en Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Variables de entorno

Copiar `.env.example` a `.env` y completar las claves:

```
ANTHROPIC_API_KEY=tu_clave_de_anthropic
OPENAI_API_KEY=tu_clave_de_openai
OPENAI_BASE_URL= # opcional: para endpoints compatibles (ej. Ollama)
...
```
## Uso

```bash
python main.py
```

Para cambiar de proveedor, editar en `main.py`:

```python
PROVEEDOR = "anthropic"   # o "openai"
MODELO = "claude-sonnet-4-6"
```

El script imprime la respuesta en modo normal y luego en streaming.