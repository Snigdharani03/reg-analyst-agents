"""Provider-agnostic factory for chat models."""

from typing import Any

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel

from reg_analyst_agents.settings import settings


def get_llm(temperature: float | None = None) -> BaseChatModel:
    """Return the chat model configured by `settings.llm_model`.

    Provider API keys (for example GOOGLE_API_KEY) are read by the provider
    package from the environment, so `.env` is loaded into it first. Variables
    already set in the environment take precedence.

    Args:
        temperature: Sampling temperature. When None, it is not passed at all,
            so the provider's default applies (some Gemini models ignore an
            explicit temperature and log a warning).

    Returns:
        A LangChain chat model for the configured provider.
    """
    load_dotenv(override=False)
    kwargs: dict[str, Any] = {}
    if temperature is not None:
        kwargs["temperature"] = temperature
    return init_chat_model(settings.llm_model, **kwargs)


def ask(prompt: str) -> str:
    """Send one prompt to the configured model and return the reply as plain text.

    Args:
        prompt: The user message to send.

    Returns:
        The text content of the model's reply.
    """
    return get_llm().invoke(prompt).text
