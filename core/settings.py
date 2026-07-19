import os
from dotenv import load_dotenv

load_dotenv()


class Settings:

    LLM_PROVIDER = os.getenv(
        "LLM_PROVIDER",
        "groq"
    ).lower()

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    GROQ_MODEL = os.getenv(
        "GROQ_MODEL",
        "llama-3.3-70b-versatile"
    )

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    OPENAI_MODEL = os.getenv(
        "OPENAI_MODEL",
        "gpt-5"
    )


    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    GEMINI_MODEL = os.getenv(
        "GEMINI_MODEL",
        "gemini-2.5-pro"
    )


    OLLAMA_MODEL = os.getenv(
        "OLLAMA_MODEL",
        "llama3.1"
    )

    OLLAMA_BASE_URL = os.getenv(
        "OLLAMA_BASE_URL",
        "http://localhost:11434"
    )


    TEMPERATURE = float(
        os.getenv("TEMPERATURE", 0)
    )

    MAX_TOKENS = int(
        os.getenv("MAX_TOKENS", 4096)
    )

    # --------------------------------------------------
    # Retry
    # --------------------------------------------------

    MAX_RETRIES = int(
        os.getenv("MAX_RETRIES", 3)
    )

    RETRY_DELAY = float(
        os.getenv("RETRY_DELAY", 1.0)
    )

    # --------------------------------------------------
    # Logging
    # --------------------------------------------------

    LOG_LEVEL = os.getenv(
        "LOG_LEVEL",
        "INFO"
    )

    LOG_FILE = os.getenv(
        "LOG_FILE",
        "logs/application.log"
    )

    # --------------------------------------------------
    # FastAPI
    # --------------------------------------------------

    HOST = os.getenv(
        "HOST",
        "0.0.0.0"
    )

    PORT = int(
        os.getenv(
            "PORT",
            8000
        )
    )

    DEBUG = os.getenv(
        "DEBUG",
        "False"
    ).lower() == "true"


settings = Settings()