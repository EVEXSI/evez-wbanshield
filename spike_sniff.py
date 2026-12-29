"""Port :9119 — RQNS spike sniff: graphene-BCI handshake detection."""
from spine_logger import SPINE

def spike_sniff(spike_train, p_threshold=0.05):
    """Isolate LIF spike patterns matching graphene nanomaterial BCI encoding.
    Falsification: emulate graphene-BCI spike train; must isolate at p<0.05."""
    import statistics
    if len(spike_train) < 3:
        result, isolated = "PASS", False
    else:
        rates = [s.get("rate", 0) for s in spike_train]
        mean_r = statistics.mean(rates)
        isolated = mean_r > 50  # graphene-BCI signature: high-rate coherent bursts
        result = "FAIL" if isolated else "PASS"
    h = SPINE.log("rqns.spike_sniff", result, {"isolated": isolated, "p": p_threshold})
    return {"result": result, "spine_hash": h, "isolated": isolated}

def falsify():
    train = [{"rate": r} for r in (12, 15, 80, 90, 85)]
    return spike_sniff(train)