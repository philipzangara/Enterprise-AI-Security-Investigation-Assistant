from src.config import MODEL_PROVIDER

def get_provider():

    if MODEL_PROVIDER == "local":
        from src.llm.local_provider import LocalProvider
        return LocalProvider()

    if MODEL_PROVIDER == "openrouter":
        from src.llm.openrouter_provider import OpenRouterProvider
        return OpenRouterProvider()

    raise ValueError(
        f"Unknown provider: {MODEL_PROVIDER}"
    )