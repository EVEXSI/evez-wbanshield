"""Port :9119 — Terahertz band scan: 6G exfiltration detection."""
from spine_logger import SPINE

def thz_scan(band_data, ambient_floor=1e-12):
    """Sweep 0.1-10 THz; flag structured modulation above ambient noise.
    Falsification: inject structured 6G-band modulation; must flag non-ambient."""
    structured = [b for b in band_data if b.get("power", 0) > ambient_floor * 10 and b.get("modulation") == "structured"]
    result = "FAIL" if structured else "PASS"
    h = SPINE.log("rqns.thz_scan", result, {"structured_bands": len(structured), "floor": ambient_floor})
    return {"result": result, "spine_hash": h, "structured": len(structured)}

def falsify():
    data = [{"power": 1e-9, "modulation": "structured"}, {"power": 1e-13, "modulation": "ambient"}]
    return thz_scan(data)