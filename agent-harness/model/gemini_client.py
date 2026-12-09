from google import genai
from dotenv import load_dotenv
from model.response import ModelResponse
from model.base import ModelClient
import os
load_dotenv()

class GeminiClient(ModelClient):
    def __init__(self, model: str = "gemini-5.6-flash"):
        self.model = model

        if not self.model:
            raise ValueError("Specify the model!!")

        self.client = genai.Client(
            os.getenv("GEMINI_API_KEY")
        )

    def generate(self, message):

        response = self.client.models.generate_content(
            self.model,
            contents = message
        )

        return ModelResponse(
            content= response.text,
            provider= "google",
            finish_reason= None
        )

        
