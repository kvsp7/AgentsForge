from abc import ABC,abstractmethod
from response import ModelResponse

class ModelClient(ABC):

    @abstractmethod
    def generate(self, message: list[dict]) -> ModelResponse:
        pass
