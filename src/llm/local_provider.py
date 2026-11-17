from openai import OpenAI

from src.config import (
    LOCAL_BASE_URL,
    LOCAL_MODEL,
    TEMPERATURE,
    MAX_TOKENS
)

from src.llm.provider import LLMProvider


class LocalProvider(LLMProvider):

    def __init__(self):
        self.client = OpenAI(
            base_url=LOCAL_BASE_URL,
            api_key="not-needed"
        )

    def chat(
        self,
        system_prompt: str,
        user_prompt: str
    ) -> str:
        response = self.client.chat.completions.create(
            model=LOCAL_MODEL,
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

        if content is None:
            return ""

        return content