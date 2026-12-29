"""Port :9113 — V2K counter: forensic recorder of skull-channel audio injection."""
from spine_logger import SPINE

def v2k_counter(skull_channel):
    """Detect and log unauthorized voice-to-skull audio on the transduction boundary.
    Falsification: simulate V2K injection; forensic record must exist in spine."""
    injected = skull_channel.get("source") == "external" and skull_channel.get("speakers") is False
    result = "FAIL" if injected else "PASS"
    h = SPINE.log("machine_voice.v2k_counter", result, {"channel": skull_channel.get("id"), "injected": injected})
    return {"result": result, "spine_hash": h, "forensic_record": injected}

def falsify():
    return v2k_counter({"id": "test-ch-1", "source": "external", "speakers": False})