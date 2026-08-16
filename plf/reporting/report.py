import json
from pathlib import Path

def render_markdown(case, events, findings, correlations, risk, mitre) -> str:
    lines = [
        f"# PLF Report — {case['id']}",
        "",
        f"**Case:** {case.get('name', case['id'])}",
        f"**Risk:** {risk['score']}/100 — **{risk['severity']}**",
        "",
        "## Events",
    ]
    lines += [f"- `{e['event_id']}` `{e['family']}` — {e['data']['step']}" for e in events]
    lines += ["", "## Detections"]
    lines += [f"- `{f['rule']}` on `{f['event_id']}`" for f in findings] or ["- None"]
    lines += ["", "## Correlations"]
    lines += [f"- `{c['from']}` → `{c['to']}` ({c['relation']})" for c in correlations] or ["- None"]
    lines += ["", "## MITRE ATT&CK (simulated)"]
    lines += [f"- `{m['technique']}` {m['name']}" for m in mitre] or ["- None"]
    return "\n".join(lines) + "\n"

def write_json(path, payload):
    Path(path).write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")
