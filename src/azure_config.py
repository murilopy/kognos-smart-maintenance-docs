import os
from dotenv import load_dotenv

# [PT] Carrega as credenciais seguras do ambiente Kognos
load_dotenv()

class AzureCognitiveConfig:
    """Configurações centralizadas para os serviços Azure da Kognos."""
    TRANSLATOR_KEY = os.getenv("AZURE_TRANSLATOR_KEY")
    TRANSLATOR_ENDPOINT = os.getenv("AZURE_TRANSLATOR_ENDPOINT")
    TRANSLATOR_REGION = os.getenv("AZURE_TRANSLATOR_REGION", "eastus")

    OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY")
    OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
    OPENAI_DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")
