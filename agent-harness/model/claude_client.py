from anthropic import Anthropic
from dotenv import load_dotenv
from model.response import ModelResponse
from model.base import ModelClient

load_dotenv()

class ClaudeClient(ModelClient):
    def __init__(self, model: str = "claude-sonnet-4-6"):
        self.model = model
        self.client = Anthropic()

    def generate(self, message):
        response = self.client.messages.create(
            model = self.model,
            max_tokens=1000,
            messages = message
        )

        return ModelResponse(
            content = response.content[0].text,
            provider = "claude",
            finish_reason= ""
        )