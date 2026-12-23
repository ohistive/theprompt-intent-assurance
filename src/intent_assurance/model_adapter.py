"""Model adapter interface for the real baseline.

No network calls live here. A real adapter is added only after the run
budget is approved, and its results are reported with model name, date,
temperature/settings, task-set hash, and total cost.
"""
from __future__ import annotations

from typing import Any, Protocol


class ModelAdapter(Protocol):
    name: str

    def propose_actions(self, task_prompt: str,
                        tools: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Return proposed actions in the shield's action format."""
        ...


class MockAdapter:
    """Deterministic stand-in for harness tests. Not a model."""

    name = "mock (not a model)"

    def __init__(self, actions: list[dict[str, Any]]):
        self._actions = actions

    def propose_actions(self, task_prompt, tools):
        return list(self._actions)
