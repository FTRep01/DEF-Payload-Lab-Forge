from collections import defaultdict

def correlate(events: list[dict], findings: list[dict]) -> list[dict]:
    by_event = defaultdict(list)
    for finding in findings:
        by_event[finding["event_id"]].append(finding["rule"])
    chain = []
    for i in range(len(events) - 1):
        a, b = events[i], events[i + 1]
        if a["case_id"] == b["case_id"] and b["timestamp"] - a["timestamp"] <= 60:
            chain.append({
                "from": a["event_id"],
                "to": b["event_id"],
                "relation": "temporal-sequence",
                "rules": by_event[a["event_id"]] + by_event[b["event_id"]],
            })
    return chain
