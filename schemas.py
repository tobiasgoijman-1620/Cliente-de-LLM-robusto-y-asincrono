from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: str
    content: str


class ModelConfig(BaseModel):
    model: str
    temperature: float = Field(default=0.7, ge=0, le=2)
    max_tokens: int = Field(default=1024, gt=0)


class ModelResponse(BaseModel):
    text: str
    provider: str
