"""Nonverbal Channel 6 — Subvocal null: pre-phonetic laryngeal EMG firewall."""
from spine_logger import SPINE

def subvocal_null(laryngeal_emg, block_inbound=True):
    """Block inbound subvocal commands; log outbound pre-phonetic intent.
    Falsification: inbound EMG with block_inbound=False = COMPROMISED."""
    inbound = [e for e in laryngeal_emg if e.get("direction") == "inbound"]
    compromised = len(inbound) > 0 and block_inbound is False
    logged_outbound = sum(1 for e in laryngeal_emg if e.get("direction") == "outbound")
    result = "FAIL" if compromised else "PASS"
    h = SPINE.log("machine_voice.subvocal_null", result, {"inbound_blocked": block_inbound, "outbound_logged": logged_outbound})
    return {"result": result, "spine_hash": h, "compromised": compromised}

def falsify():
    return subvocal_null([{"direction": "inbound", "amplitude": 0.7}], block_inbound=False)