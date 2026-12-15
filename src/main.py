from src.pipeline import run_pipeline
from config.settings import settings

if __name__ == "__main__":
    print(f"Projeto iniciado | Modelo: {settings.MODEL_NAME} | Index: {settings.PINECONE_INDEX}")
    run_pipeline(limit=3)
