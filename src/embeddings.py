import hashlib
from openai import OpenAI
from config.settings import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


def get_embedding(text: str) -> list[float]:
    if settings.USE_MOCK_EMBEDDINGS:
        digest = hashlib.sha256(text.encode("utf-8")).digest()
        return [((digest[i % len(digest)] / 255.0) * 2.0) - 1.0 for i in range(1536)]

    res = client.embeddings.create(input=text, model=settings.EMBEDDING_MODEL)
    return res.data[0].embedding
