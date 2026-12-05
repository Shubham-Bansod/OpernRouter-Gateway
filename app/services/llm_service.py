
from langchain_openrouter import ChatOpenRouter


def get_llm(model_name: str):

    return ChatOpenRouter(
        model=model_name,
        temperature=0,
        max_retries=2
    )
