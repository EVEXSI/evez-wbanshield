"""Nonverbal Channel 3 — Expression audit: micro-expression forensic pixels."""
from spine_logger import SPINE

def expression_audit(emg_frames, cloud_upload=False):
    """Audit facial EMG sub-20ms for lie/intent detection. Pixels, not cloud.
    Falsification: cloud_upload=True = COMPROMISED by definition."""
    compromised = cloud_upload is True
    flagged = any(f.get("asymmetry", 0) > 0.6 for f in emg_frames)
    result = "FAIL" if compromised or flagged else "PASS"
    h = SPINE.log("vcl.expression_audit", result, {"flagged_frames": sum(1 for f in emg_frames if f.get("asymmetry", 0) > 0.6), "cloud": cloud_upload})
    return {"result": result, "spine_hash": h, "compromised": compromised}

def falsify():
    return expression_audit([{"asymmetry": 0.8}], cloud_upload=True)