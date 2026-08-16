import argparse
import json
from pathlib import Path
from plf.scenarios.compiler import load_case, compile_case
from plf.telemetry.normalize import normalize
from plf.detection.rules import detect
from plf.correlation.graph import correlate
from plf.risk.scoring import score
from plf.mitre.map import map_events
from plf.reporting.report import render_markdown, write_json
from plf.integrity.manifest import write_manifest

def pipeline(case):
    events = normalize(compile_case(case))
    findings = detect(events)
    correlations = correlate(events, findings)
    risk = score(events, findings, correlations)
    mitre = map_events(events)
    return {"case": case, "events": events, "findings": findings,
            "correlations": correlations, "risk": risk, "mitre": mitre}

def main():
    parser = argparse.ArgumentParser(prog="plf", description="Payload Lab Forge")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_cases = sub.add_parser("cases")
    p_cases.add_argument("--dir", default="cases")

    p_run = sub.add_parser("run")
    p_run.add_argument("case")
    p_run.add_argument("--out", default="artifacts/run")

    p_gen = sub.add_parser("generate")
    p_gen.add_argument("case")
    p_gen.add_argument("--out", default="artifacts/generated.json")

    p_report = sub.add_parser("report")
    p_report.add_argument("dir")
    p_report.add_argument("--format", choices=["md", "html"], default="md")

    args = parser.parse_args()

    if args.cmd == "cases":
        for p in sorted(Path(args.dir).glob("*.yaml")):
            print(p)
        return

    if args.cmd == "generate":
        payload = pipeline(load_case(args.case))
        write_json(args.out, payload)
        print(args.out)
        return

    if args.cmd == "run":
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        result = pipeline(load_case(args.case))
        write_json(out / "events.json", result["events"])
        write_json(out / "findings.json", result["findings"])
        write_json(out / "correlations.json", result["correlations"])
        write_json(out / "risk.json", result["risk"])
        write_json(out / "mitre.json", result["mitre"])
        (out / "report.md").write_text(
            render_markdown(result["case"], result["events"], result["findings"],
                            result["correlations"], result["risk"], result["mitre"]),
            encoding="utf-8")
        write_manifest(out)
        print(f"Completed: {out}")
        return

    if args.cmd == "report":
        p = Path(args.dir) / "report.md"
        print(p.read_text(encoding="utf-8"))

if __name__ == "__main__":
    main()
