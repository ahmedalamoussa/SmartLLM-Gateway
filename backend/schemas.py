from pydantic import BaseModel
from typing import Literal


class ChatRequest(BaseModel):
    prompt: str
    model: str = "auto"
    strategy: Literal["round_robin", "latency"] = "round_robin"