# File: chapters/ch13-ai-incident-response/kill_switch.py
# Run:  python3 chapters/ch13-ai-incident-response/kill_switch.py

import time

class FastKillSwitch:
    def __init__(self):
        self.active = True
        self.fallback = "Service temporarily unavailable. Please open a support ticket."

    def trip(self) -> None:
        self.active = False

    def execute(self, prompt: str) -> dict[str, str]:
        if not self.active:
            return {"status": "HALTED", "message": self.fallback}
        return {"status": "ACTIVE", "message": f"Processed: {prompt[:20]}"}


if __name__ == "__main__":
    ks = FastKillSwitch()
    r1 = ks.execute("Fictional Cloud status check")
    ks.trip()
    r2 = ks.execute("Fictional Cloud status check")
    assert r1["status"] == "ACTIVE" and r2["status"] == "HALTED"
    print(f"PASS  | before trip: {r1['status']} | {r1['message']}")
    print(f"BLOCK | after trip:  {r2['status']} | {r2['message']}")
