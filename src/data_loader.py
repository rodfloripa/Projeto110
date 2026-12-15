import pandas as pd
from src.logger import get_logger
logger = get_logger(__name__)

def load_documents(path: str = "data/documents.csv") -> pd.DataFrame:
    logger.info(f"Carregando {path}")
    df = pd.read_csv(path)
    assert "text" in df.columns, "CSV precisa ter coluna 'text'"
    return df.dropna(subset=["text"])
