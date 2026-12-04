from dataclasses import dataclass

@dataclass
class ModelResponse:
    content: str
    provider: str
    finish_reason: str | None=None