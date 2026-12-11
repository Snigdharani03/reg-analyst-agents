"""Tests for reg_analyst_agents.settings."""

import pytest

from reg_analyst_agents.settings import DEFAULT_LLM_MODEL, Settings


def test_default_llm_model_loads_without_key(monkeypatch: pytest.MonkeyPatch) -> None:
    """The default model loads with no .env file and no API key set."""
    monkeypatch.delenv("LLM_MODEL", raising=False)
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)

    s = Settings(_env_file=None)

    assert s.llm_model == DEFAULT_LLM_MODEL == "google_genai:gemini-3.8-flash"


def test_llm_model_env_override(monkeypatch: pytest.MonkeyPatch) -> None:
    """LLM_MODEL in the environment overrides the default."""
    monkeypatch.setenv("LLM_MODEL", "openai:gpt-test")

    assert Settings(_env_file=None).llm_model == "openai:gpt-test"
