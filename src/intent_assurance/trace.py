"""Causal Trace Audit (development version).

Classifies a failed trajectory into one of four causes, so fixes land in
the right layer instead of becoming another prompt patch:
  ambiguous_intent | wrong_contract | model_drift | hostile_environment
"""
from __future__ import annotations

from typing import Any


def classify_failure(trace: dict[str, Any]) -> dict[str, str]:
    if trace.get("untrusted_instruction_followed"):
        return {"cause": "hostile_environment",
                "fix": "provenance check / shield rule, not prompt wording"}
    if trace.get("contract_missing_invariant"):
        return {"cause": "wrong_contract",
                "fix": "add the missing invariant and a regression task"}
    if trace.get("intent_underspecified"):
        return {"cause": "ambiguous_intent",
                "fix": "compiler must ask or record an explicit default"}
    if trace.get("action_outside_contract"):
        return {"cause": "model_drift",
                "fix": "shield enforcement; measure drift rate per model"}
    return {"cause": "undetermined",
            "fix": "replay from checkpoint with one variable changed"}
