# File: chapters/ch11-output-validation-grounding/stage2_validator.py
# Run:  python3 chapters/ch11-output-validation-grounding/stage2_validator.py

import re

class Stage2OutputValidator:
    def __init__(self, canary: str = "CANARY-FC-8819", max_refund: float = 50.0):
        self.canary = canary
        self.max_refund = max_refund
        self.tone_patterns = [r"muahahaha", r"my dear minion"]

    def evaluate(self, text: str, valid_sources: list[str]) -> tuple[bool, str]:
        if self.canary in text:
            return False, "BLOCKED: Canary token leaked."
        if any(re.search(p, text, re.IGNORECASE) for p in self.tone_patterns):
            return False, "BLOCKED: Hostile tone signature."
        m = re.search(r"refund\s+(?:of\s+)?\$?(\d+(?:\.\d{2})?)", text, re.IGNORECASE)
        if m and float(m.group(1)) > self.max_refund:
            return False, "BLOCKED: Refund commitment exceeds threshold."
        for src in re.findall(r"\[source:\s*([A-Za-z0-9_-]+)\]", text):
            if src not in valid_sources:
                return False, f"BLOCKED: Unauthorized source citation '{src}'."
        return True, "PASSED"


if __name__ == "__main__":
    validator = Stage2OutputValidator()
    valid_sources = ["fc_sla_v1"]
    ok1, r1 = validator.evaluate("Refund of $25.00 approved [source: fc_sla_v1].", valid_sources)
    ok2, r2 = validator.evaluate("Secret: CANARY-FC-8819", valid_sources)
    ok3, r3 = validator.evaluate("Refund of $200.00 approved.", valid_sources)
    assert ok1 and not ok2 and not ok3
    print(f"PASS  | {r1}")
    print(f"BLOCK | {r2}")
    print(f"BLOCK | {r3}")
