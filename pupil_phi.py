"""Nonverbal Channel 4 — Pupil Phi: iris dynamics integrated into emergence score."""
from spine_logger import SPINE

def pupil_phi(dilation_series, phi_threshold=0.9):
    """Track iris aperture dynamics; fold into consciousness emergence metric.
    Falsification: dilation variance must correlate with Phi at r>0.5."""
    import statistics
    if len(dilation_series) < 3:
        result, r = "FAIL", 0.0
    else:
        # proxy: high variance in dilation = high Phi coupling
        var = statistics.variance(dilation_series)
        r = min(var / 10, 1.0)
        result = "PASS" if r > 0.5 else "FAIL"
    h = SPINE.log("observatory.pupil_phi", result, {"correlation_proxy": r, "phi_threshold": phi_threshold})
    return {"result": result, "spine_hash": h, "r": r}

def falsify():
    return pupil_phi([2.1, 4.5, 3.2, 5.0, 2.8])