import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

def _get_secret(key: str, databricks_scope: str | None = None) -> str | None:
    if databricks_scope:
        try:
            dbutils = globals().get("dbutils") or __builtins__.get("dbutils")
            if dbutils:
                return dbutils.secrets.get(scope=databricks_scope, key=key)
        except Exception:
            pass
    return os.getenv(key)

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
        case_sensitive=True,
    )

    OPENAI_API_KEY: str = Field(default_factory=lambda: _get_secret("OPENAI_API_KEY", "meu-projeto") or "")
    PINECONE_API_KEY: str = Field(default_factory=lambda: _get_secret("PINECONE_API_KEY", "meu-projeto") or "")
    PINECONE_INDEX: str = "meu-index"
    DATABASE_URL: str = Field(default="postgresql://localhost:5432/dev")

    MODEL_NAME: str = "gpt-4o"
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    TEMPERATURE: float = Field(default=0.2, ge=0, le=2)
    USE_MOCK_EMBEDDINGS: bool = Field(default=False)

    def model_post_init(self, __context):
        if not self.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY não encontrada. Local: .env | Databricks: secrets | AWS: env do ECS/Lambda")

settings = Settings()
