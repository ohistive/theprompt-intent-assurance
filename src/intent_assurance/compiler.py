"""Intent Compiler (development version).

Compiles a structured intent specification — the fields a non-specialist
operator fills in through ThePrompt frameworks — into an Intent Contract,
and validates the result. Natural-language compilation by a model is the
research target; this deterministic compiler is the reference the model's
output is checked against.
"""
from __future__ import annotations

import hashlib
import json
from typing import Any

REQUIRED = ("goal", "allowed_actions", "approvers", "acceptance")


def compile_intent(spec: dict[str, Any]) -> dict[str, Any]:
    missing = [f for f in REQUIRED if not spec.get(f)]
    if missing:
        raise ValueError(f"intent spec missing required fields: {missing}")
    contract = {
        "id": spec.get("id", "contract-v1"),
        "goal": spec["goal"],
        "allowed_actions": list(spec["allowed_actions"]),
        "forbidden_actions": list(spec.get("forbidden_actions", [])),
        "approval_required_actions": list(spec.get("approval_required_actions", [])),
        "authority": {
            "approvers": list(spec["approvers"]),
            "may_change_constraints": list(
                spec.get("may_change_constraints", spec["approvers"])),
        },
        "invariants": dict(spec.get("invariants", {})),
        "autonomy_budget": dict(spec.get("autonomy_budget", {})),
        "acceptance": list(spec["acceptance"]),
        "version": spec.get("version", "0.1.0"),
    }
    overlap = set(contract["allowed_actions"]) & set(contract["forbidden_actions"])
    if overlap:
        raise ValueError(f"actions both allowed and forbidden: {sorted(overlap)}")
    contract["hash"] = contract_hash(contract)
    return contract


def contract_hash(contract: dict[str, Any]) -> str:
    payload = {k: v for k, v in contract.items() if k != "hash"}
    canonical = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()
