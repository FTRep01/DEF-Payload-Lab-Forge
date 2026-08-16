RULES = {
    "PLF-PROC-001": lambda e: e["family"] == "discovery" or e["data"].get("metadata", {}).get("action") == "simulated_execution",
    "PLF-ENC-001": lambda e: e["data"].get("metadata", {}).get("encoding") == "base64",
    "PLF-STAGE-001": lambda e: e["family"] == "staging",
}

def detect(events: list[dict]) -> list[dict]:
    findings = []
    for event in events:
        for rule_id, predicate in RULES.items():
            if predicate(event):
                findings.append({
                    "rule": rule_id,
                    "event_id": event["event_id"],
                    "severity": "medium",
                    "reason": f"Matched controlled laboratory pattern {rule_id}",
                })
    return findings
