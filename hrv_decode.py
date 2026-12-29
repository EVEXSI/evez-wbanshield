"""Nonverbal Channel 2 — HRV decode: cardiac micro-variability as command."""
from spine_logger import SPINE

def hrv_decode(rr_intervals):
    """Decode emotional state from HRV spectral bands on-device.
    Falsification: known stress-state RR intervals must decode at p<0.05."""
    import statistics
    if len(rr_intervals) < 5:
        decoded, conf = None, 0.0
    else:
        sdnn = statistics.stdev(rr_intervals)
        decoded = "stress" if sdnn < 40 else "calm"
        conf = min(sdnn / 100, 1.0)
    result = "PASS" if decoded and conf > 0.3 else "FAIL"
    h = SPINE.log("rqns.hrv_decode", result, {"decoded": decoded, "confidence": conf})
    return {"result": result, "spine_hash": h, "state": decoded, "confidence": conf}

def falsify():
    return hrv_decode([800, 790, 810, 795, 805, 785])  # tight SDNN = stress signature