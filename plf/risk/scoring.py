BASE = {"discovery": 10, "staging": 20, "execution": 40, "unknown": 5}

def score(events: list[dict], findings: list[dict], correlations: list[dict]) -> dict:
    base = sum(BASE.get(e["family"], BASE["unknown"]) for e in events)
    detection_bonus = min(len(findings) * 4, 20)
    chain_bonus = min(len(correlations) * 6, 20)
    total = min(base + detection_bonus + chain_bonus, 100)
    severity = "LOW" if total < 30 else "MEDIUM" if total < 60 else "HIGH" if total < 85 else "CRITICAL"
    return {
        "score": total,
        "severity": severity,
        "components": {
            "event_weight": base,
            "detection_bonus": detection_bonus,
            "correlation_bonus": chain_bonus,
        },
    }
