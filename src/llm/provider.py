from abc import ABC, abstractmethod

class LLMProvider(ABC):

    @abstractmethod
    def chat(
        self,
        system_prompt: str,
        user_prompt: str
    ) -> str:
        pass
    