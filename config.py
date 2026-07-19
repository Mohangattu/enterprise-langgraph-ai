
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama

from core.settings import settings
from core.exceptions import ConfigurationError


def get_llm():
    """
    Return the configured LLM instance.
    """

    provider = settings.LLM_PROVIDER

    if provider == "groq":
        if not settings.GROQ_API_KEY:
            raise ConfigurationError(
                "GROQ_API_KEY is not set in environment variables."
            )
        return ChatGroq(
            api_key=settings.GROQ_API_KEY,
            model=settings.GROQ_MODEL,
            temperature=settings.TEMPERATURE,
            max_tokens=settings.MAX_TOKENS,
        )

    elif provider == "openai":
        if not settings.OPENAI_API_KEY:
            raise ConfigurationError(
                "OPENAI_API_KEY is not set in environment variables."
            )
        return ChatOpenAI(
            api_key=settings.OPENAI_API_KEY,
            model=settings.OPENAI_MODEL,
            temperature=settings.TEMPERATURE,
            max_tokens=settings.MAX_TOKENS,
        )

    elif provider == "gemini":
        if not settings.GEMINI_API_KEY:
            raise ConfigurationError(
                "GEMINI_API_KEY is not set in environment variables."
            )
        return ChatGoogleGenerativeAI(
            google_api_key=settings.GEMINI_API_KEY,
            model=settings.GEMINI_MODEL,
            temperature=settings.TEMPERATURE,
            max_output_tokens=settings.MAX_TOKENS,
        )

    elif provider == "ollama":
        return ChatOllama(
            model=settings.OLLAMA_MODEL,
            base_url=settings.OLLAMA_BASE_URL,
            temperature=settings.TEMPERATURE,
        )

    raise ConfigurationError(
        f"Unsupported LLM provider: '{provider}'. "
        f"Choose from: groq, openai, gemini, ollama."
    )


llm = get_llm()