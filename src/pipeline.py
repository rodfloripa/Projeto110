from src.data_loader import load_documents
from src.embeddings import get_embedding
from src.logger import get_logger
from config.settings import settings

logger = get_logger(__name__)

def run_pipeline(limit: int = 5):
    logger.info(f"Iniciando pipeline com modelo {settings.MODEL_NAME}")
    df = load_documents().head(limit)
    df["embedding_dim"] = df["text"].apply(lambda t: len(get_embedding(t)))
    logger.info(f"Embeddings gerados: {len(df)} docs")
    return df

if __name__ == "__main__":
    print(run_pipeline())
