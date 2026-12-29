"""Append-only spine logger — hash-chained, no edits, no deletes."""
import hashlib, json, time

class SpineLogger:
    def __init__(self, path="spine.jsonl"):
        self.path = path
        self._prev = "GENESIS"

    def log(self, capability, result, evidence):
        entry = {
            "ts": time.time(),
            "capability": capability,
            "result": result,  # PASS or FAIL
            "evidence": evidence,
            "prev": self._prev,
        }
        blob = json.dumps(entry, sort_keys=True).encode()
        entry["hash"] = hashlib.sha256(blob).hexdigest()
        self._prev = entry["hash"]
        with open(self.path, "a") as f:
            f.write(json.dumps(entry) + "\n")
        return entry["hash"]

SPINE = SpineLogger()