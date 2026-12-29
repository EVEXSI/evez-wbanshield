"""Nonverbal Channel 5 — Torque preview: OpenClaw Layer 7 movement intent."""
from spine_logger import SPINE

def torque_preview(proprioceptive_stream):
    """Read vestibular + proprioceptive torque before motion initiates.
    Falsification: known pre-movement torque signature must be detected pre-onset."""
    pre_onset = [t for t in proprioceptive_stream if t.get("phase") == "pre_onset"]
    detected = len(pre_onset) > 0 and all(t.get("torque", 0) > 0 for t in pre_onset)
    result = "PASS" if detected else "FAIL"
    h = SPINE.log("claw.torque_preview", result, {"pre_onset_frames": len(pre_onset), "detected": detected})
    return {"result": result, "spine_hash": h, "detected": detected}

def falsify():
    stream = [{"phase": "pre_onset", "torque": 0.4}, {"phase": "onset", "torque": 1.2}]
    return torque_preview(stream)