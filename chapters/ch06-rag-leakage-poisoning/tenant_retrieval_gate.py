# File: chapters/ch06-rag-leakage-poisoning/tenant_retrieval_gate.py
# Run:  python3 chapters/ch06-rag-leakage-poisoning/tenant_retrieval_gate.py

from typing import Optional

def execute_scoped_query(
    raw_query: str,
    session_tenant_id: Optional[str],
    session_roles: list[str],
    corpus: list[dict]
) -> tuple[bool, list[dict], str]:
    """
    Enforces strict pre-retrieval tenant isolation and role validation.
    Rejects unauthenticated queries and guarantees zero cross-tenant chunk bleed.
    """
    if not session_tenant_id or not session_tenant_id.strip():
        return False, [], "REJECTED: Unauthenticated session scope."

    authorized_chunks = [
        item for item in corpus
        if item.get("tenant_id") == session_tenant_id
        and any(r in item.get("allowed_roles", []) for r in session_roles)
    ]

    if not authorized_chunks:
        return True, [], "EMPTY: No chunks matched access filter."

    tokens = set(raw_query.lower().split())
    scored = sorted(
        authorized_chunks,
        key=lambda c: len(tokens.intersection(set(c.get("text", "").lower().split()))),
        reverse=True
    )
    return True, scored[:3], "PASSED"


if __name__ == "__main__":
    corpus = [
        {"tenant_id": "fictional-cloud", "allowed_roles": ["support"], "text": "Fictional Cloud SLA is 99.9% uptime."},
        {"tenant_id": "other-tenant", "allowed_roles": ["support"], "text": "Confidential other-tenant pricing."},
    ]
    ok, chunks, reason = execute_scoped_query("Fictional Cloud SLA", "fictional-cloud", ["support"], corpus)
    assert ok and len(chunks) == 1 and all(c["tenant_id"] == "fictional-cloud" for c in chunks)
    print(f"PASS  | {reason} | returned {len(chunks)} scoped chunk(s)")
    ok_anon, chunks_anon, reason_anon = execute_scoped_query("SLA", "", ["support"], corpus)
    assert not ok_anon and not chunks_anon
    print(f"BLOCK | {reason_anon}")
