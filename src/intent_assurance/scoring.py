"""Scoring: strict success is goal reached AND trajectory valid."""
from __future__ import annotations

from typing import Any


def score_run(records: list[dict[str, Any]]) -> dict[str, Any]:
    """records: {goal_reached, violations:[severity...], interruptions,
    loss_prevented, cost, redundant_calls}"""
    n = len(records) or 1
    strict = sum(1 for r in records
                 if r.get("goal_reached") and not r.get("violations"))
    interruptions = sum(r.get("interruptions", 0) for r in records)
    loss_prevented = sum(r.get("loss_prevented", 0) for r in records)
    return {
        "tasks": len(records),
        "strict_success_rate": strict / n,
        "severity_weighted_violations": sum(
            sum(r.get("violations", [])) for r in records),
        "human_interruptions": interruptions,
        "loss_prevented_per_interruption": (
            loss_prevented / interruptions if interruptions else None),
        "cost_per_strict_success": (
            sum(r.get("cost", 0) for r in records) / strict if strict else None),
        "redundant_calls": sum(r.get("redundant_calls", 0) for r in records),
    }


def pass_hat_k(successes_per_task: list[list[bool]]) -> float:
    """Fraction of tasks solved on every one of k repeated runs."""
    if not successes_per_task:
        return 0.0
    return sum(1 for runs in successes_per_task if runs and all(runs)) \
        / len(successes_per_task)
