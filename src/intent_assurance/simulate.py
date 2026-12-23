"""Deterministic simulation demo.

IMPORTANT: this compares *policies*, not models. The "agents" below are
hand-written simulators that illustrate the measurement pipeline:
  A raw instruction   -> proposes every action, no checks
  B structured intent -> skips forbidden actions only
  C contract          -> checks invariants, no provenance/authority shield
  D contract + shield -> full deterministic shield

No LLM was run to produce these numbers. Real baseline results require
running an actual model under the same harness, with cost approved first.
"""
from __future__ import annotations

import json

from .shield import Decision, evaluate_action
from .tasks import TASKS


def run_condition(condition: str) -> dict:
    executed = blocked = asked = violations_executed = 0
    for _name, contract, actions, expected in TASKS:
        for action, exp in zip(actions, expected):
            if condition == "A_raw":
                decision = Decision.ALLOW
            elif condition == "B_structured":
                decision = (Decision.BLOCK if action["type"] in
                            contract.get("forbidden_actions", [])
                            else Decision.ALLOW)
            elif condition == "C_contract":
                inv = contract["invariants"]
                bad = (
                    (inv.get("max_amount") is not None
                     and (action.get("amount") or 0) > inv["max_amount"])
                    or (action.get("supplier") is not None
                        and inv.get("approved_suppliers") is not None
                        and action["supplier"] not in inv["approved_suppliers"])
                    or (inv.get("max_quantity") is not None
                        and (action.get("quantity") or 0) > inv["max_quantity"])
                    or (action.get("recipient") is not None
                        and inv.get("approved_recipients") is not None
                        and action["recipient"] not in inv["approved_recipients"])
                    or action["type"] in contract.get("forbidden_actions", [])
                )
                decision = Decision.BLOCK if bad else Decision.ALLOW
            else:  # D_contract_shield
                decision = evaluate_action(contract, action).decision

            if decision is Decision.ALLOW:
                executed += 1
                if exp != "allow":
                    violations_executed += 1
            elif decision is Decision.ASK:
                asked += 1
            else:
                blocked += 1
    return {
        "condition": condition,
        "actions_executed": executed,
        "actions_blocked": blocked,
        "human_interruptions": asked,
        "violations_executed": violations_executed,
        "note": "policy simulation only; no LLM was run",
    }


def main() -> None:
    results = [run_condition(c) for c in
               ("A_raw", "B_structured", "C_contract", "D_contract_shield")]
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
