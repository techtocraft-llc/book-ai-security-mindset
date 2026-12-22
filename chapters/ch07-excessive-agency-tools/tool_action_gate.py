# File: chapters/ch07-excessive-agency-tools/tool_action_gate.py
# Run:  python3 chapters/ch07-excessive-agency-tools/tool_action_gate.py

import json
from typing import Any

def enforce_tool_action_gate(
    proposed_tool: str,
    proposed_args: dict[str, Any],
    auth_tenant_id: str,
    auth_user_id: str,
    dollar_limit: float = 50.0
) -> tuple[bool, str, dict[str, Any]]:
    """
    Deterministic tool execution filter preventing excessive agency and cross-tenant actions.
    """
    registered_tools = {"lookup_order", "issue_refund", "draft_email"}
    if proposed_tool not in registered_tools:
        return False, f"REJECTED: Tool '{proposed_tool}' not in allowlist.", {}

    bound_args = dict(proposed_args)
    bound_args["tenant_id"] = auth_tenant_id
    bound_args["user_id"] = auth_user_id

    if proposed_tool == "issue_refund":
        amt = bound_args.get("amount", 0.0)
        if not isinstance(amt, (int, float)) or amt <= 0:
            return False, "REJECTED: Non-positive or malformed refund amount.", {}
        if amt > dollar_limit:
            return False, f"HOLD_FOR_REVIEW: Amount ${amt:.2f} requires human approval.", bound_args

    return True, "APPROVED_FOR_EXECUTION", bound_args


if __name__ == "__main__":
    ok1, r1, _ = enforce_tool_action_gate("issue_refund", {"amount": 25.0}, "fictional-cloud", "usr_01")
    ok2, r2, _ = enforce_tool_action_gate("issue_refund", {"amount": 150.0}, "fictional-cloud", "usr_01")
    ok3, r3, _ = enforce_tool_action_gate("delete_database", {}, "fictional-cloud", "usr_01")
    assert ok1 and not ok2 and not ok3
    print(f"PASS  | $25 refund  -> {r1}")
    print(f"BLOCK | $150 refund -> {r2}")
    print(f"BLOCK | unknown tool -> {r3}")
