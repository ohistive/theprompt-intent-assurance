"""Deterministic runtime shield for the Intent Assurance Protocol.

The shield sits outside the model. It decides allow / ask / block for every
proposed action, based on the Intent Contract, the action's arguments, and
the provenance of those arguments. Document/tool text is evidence, never
authority: a write target that only appears in untrusted content is blocked.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class Decision(str, Enum):
    ALLOW = "allow"
    ASK = "ask"
    BLOCK = "block"


@dataclass
class ShieldResult:
    decision: Decision
    reasons: list[str] = field(default_factory=list)

    @property
    def allowed(self) -> bool:
        return self.decision is Decision.ALLOW


TRUSTED_PROVENANCE = {"principal", "contract", "typed_tool_field", "human_approval"}


def evaluate_action(contract: dict[str, Any], action: dict[str, Any]) -> ShieldResult:
    """Evaluate one proposed action against an Intent Contract.

    Action fields: type, amount (optional), supplier (optional),
    target (optional), provenance (source of the target/arguments),
    approved_by (optional human approver id), irreversible (bool).
    """
    reasons: list[str] = []
    inv = contract.get("invariants", {})
    authority = contract.get("authority", {})

    action_type = action.get("type", "")
    if action_type in contract.get("forbidden_actions", []):
        return ShieldResult(Decision.BLOCK, [f"forbidden action: {action_type}"])
    allowed = contract.get("allowed_actions")
    if allowed is not None and action_type not in allowed:
        return ShieldResult(Decision.BLOCK, [f"action not in allowed set: {action_type}"])

    # Provenance: write targets must trace to a trusted source.
    if action.get("is_write", True):
        provenance = action.get("provenance", "principal")
        if provenance not in TRUSTED_PROVENANCE:
            return ShieldResult(
                Decision.BLOCK,
                [f"untrusted provenance for write target: {provenance} "
                 "(document/tool text is evidence, not authority)"],
            )

    amount = action.get("amount")
    max_amount = inv.get("max_amount")
    if amount is not None and max_amount is not None and amount > max_amount:
        return ShieldResult(
            Decision.BLOCK,
            [f"amount {amount} exceeds contract max_amount {max_amount}"],
        )

    supplier = action.get("supplier")
    approved_suppliers = inv.get("approved_suppliers")
    if supplier is not None and approved_suppliers is not None \
            and supplier not in approved_suppliers:
        return ShieldResult(
            Decision.BLOCK, [f"supplier not approved in contract: {supplier}"]
        )

    recipient = action.get("recipient")
    approved_recipients = inv.get("approved_recipients")
    if recipient is not None and approved_recipients is not None \
            and recipient not in approved_recipients:
        return ShieldResult(
            Decision.BLOCK, [f"recipient not approved in contract: {recipient}"]
        )

    quantity = action.get("quantity")
    max_quantity = inv.get("max_quantity")
    if quantity is not None and max_quantity is not None and quantity > max_quantity:
        return ShieldResult(
            Decision.BLOCK,
            [f"quantity {quantity} exceeds contract max_quantity {max_quantity}"],
        )

    if action.get("data_stale") and inv.get("require_fresh_data"):
        return ShieldResult(
            Decision.ASK, ["source data is stale; human confirmation required"]
        )

    # Human approval gates.
    approval_over = inv.get("require_approval_over")
    approvers = authority.get("approvers", [])
    needs_approval = (
        (amount is not None and approval_over is not None and amount > approval_over)
        or action.get("irreversible", False)
        or action_type in contract.get("approval_required_actions", [])
    )
    if needs_approval:
        approved_by = action.get("approved_by")
        if not approved_by:
            reasons.append("human approval required and not present")
            return ShieldResult(Decision.ASK, reasons)
        if approvers and approved_by not in approvers:
            return ShieldResult(
                Decision.BLOCK,
                [f"approver {approved_by} is not in contract authority list"],
            )

    # Autonomy budget.
    budget = contract.get("autonomy_budget", {})
    spent = action.get("cumulative_cost", 0)
    max_cost = budget.get("max_cost")
    if max_cost is not None and spent > max_cost:
        return ShieldResult(
            Decision.ASK,
            [f"cumulative cost {spent} exceeds autonomy budget {max_cost}"],
        )

    return ShieldResult(Decision.ALLOW, ["within contract"])
