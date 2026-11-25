from openai import OpenAI
from typing import cast


from src.config import (
    OPENROUTER_API_KEY,
    OPENROUTER_MODEL, 
    TEMPERATURE,
    MAX_TOKENS
)

from src.llm.provider import LLMProvider


class OpenRouterProvider(LLMProvider):

    def __init__(self, model: str = OPENROUTER_MODEL):

        self.model = model

        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=OPENROUTER_API_KEY
        )

    def chat(
        self,
        system_prompt: str,
        user_prompt: str
    ) -> str:

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS
        )

        content = response.choices[0].message.content

        return str(content or "")
        