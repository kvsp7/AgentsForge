import httpx
from model.base import ModelClient
from model.response import ModelResponse

class OllamaClient(ModelClient):
    def __init__(self,
                 model: str = "phi3",
                 base_url: str = "http://localhost:11434",
                 timeout: float = 120.0 ):
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def generate(self, message: list[dict]) -> ModelResponse:

        url = f"{self.base_url}/api/chat"
        payload = {
            "model":self.model,
            "messages": message,
            "stream" : False
        }

        response = httpx.post(
            url,
            json=payload,
            timeout=self.timeout
        )

        response.raise_for_status()

        data = response.json()

        return ModelResponse(
          content = data.get("message", {}).get("content", ""),
          provider = "ollama",
          finish_reason = data.get("done_reason")
        )


c = OllamaClient()

m =[
    {
        "role":"user",
        "content":"Hello"
    }]

r=c.generate(m)

print(r.provider, r.content)