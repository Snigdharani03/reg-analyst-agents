"""Tests for reg_analyst_agents.llm (mocked model: no network, no API key)."""

from typing import Any

import pytest
from langchain_core.language_models.fake_chat_models import FakeListChatModel

from reg_analyst_agents import llm


@pytest.fixture
def init_calls(monkeypatch: pytest.MonkeyPatch) -> list[tuple[str, dict[str, Any]]]:
    """Replace init_chat_model with a fake that records its arguments."""
    calls: list[tuple[str, dict[str, Any]]] = []

    def fake_init_chat_model(model: str, **kwargs: Any) -> FakeListChatModel:
        calls.append((model, kwargs))
        return FakeListChatModel(responses=["fake reply"])

    monkeypatch.setattr(llm, "load_dotenv", lambda **_: None)
    monkeypatch.setattr(llm, "init_chat_model", fake_init_chat_model)
    monkeypatch.setattr(llm.settings, "llm_model", "provider:some-model")
    return calls


def test_get_llm_passes_temperature_when_given(
    init_calls: list[tuple[str, dict[str, Any]]],
) -> None:
    """An explicit temperature is forwarded with the configured model."""
    llm.get_llm(temperature=0.5)

    assert init_calls == [("provider:some-model", {"temperature": 0.5})]


def test_get_llm_passes_zero_temperature(
    init_calls: list[tuple[str, dict[str, Any]]],
) -> None:
    """Temperature 0 is a real value and must still be forwarded."""
    llm.get_llm(temperature=0)

    assert init_calls == [("provider:some-model", {"temperature": 0})]


def test_get_llm_omits_temperature_by_default(
    init_calls: list[tuple[str, dict[str, Any]]],
) -> None:
    """With no temperature, none is passed to init_chat_model."""
    llm.get_llm()

    assert init_calls == [("provider:some-model", {})]


def test_ask_returns_reply_text(
    init_calls: list[tuple[str, dict[str, Any]]],
) -> None:
    """ask() returns the reply as a plain string."""
    reply = llm.ask("hello?")

    assert reply == "fake reply"
    assert isinstance(reply, str)
    assert len(init_calls) == 1
