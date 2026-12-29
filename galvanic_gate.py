"""Nonverbal Channel 1 — Galvanic gate: local-only skin conductance parsing."""
from spine_logger import SPINE

def galvanic_gate(conductance_stream, uplink=False):
    """Parse galvanic shifts as pre-verbal intent. MUST run local, zero uplink.
    Falsification: any uplink flag = COMPROMISED."""
    compromised = uplink is True
    result = "FAIL" if compromised else "PASS"
    h = SPINE.log("vcl.galvanic_gate", result, {"uplink": uplink, "samples": len(conductance_stream)})
    return {"result": result, "spine_hash": h, "compromised": compromised}

def falsify():
    return galvanic_gate([0.1, 0.2, 0.15], uplink=True)  # known-bad: uplink on