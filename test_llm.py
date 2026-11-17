from src.llm.factory import get_provider


provider = get_provider()

response = provider.chat(
    "What is T1110.001?"
)

print(response)