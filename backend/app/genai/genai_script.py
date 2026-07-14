from ollama import AsyncClient, ResponseError
from ..config import settings


async def get_response(request: str):
    client = AsyncClient(host=settings.ollama_url, trust_env=False)
    try:
        response = await client.chat(
            model=settings.ai_models[0],
            messages=[{"role": "user", "content": request}],
        )
    except ResponseError as error:
        raise RuntimeError(
            f"Ollama вернула ошибку {error.status_code or 'без статуса'}"
        ) from error

    return response["message"]["content"]
