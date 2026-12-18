#!/usr/bin/env python3
"""Build a Markdown SEO report from a JSON input file."""
import argparse
import json
from pathlib import Path

REQUIRED = ("issue", "evidence", "impact", "recommendation", "priority")

def esc(value):
    return str(value if value is not None else "").replace("|", "\\|").replace("\n", " ")

def build(data, title):
    findings = data.get("findings", [])
    lines = [
        f"# {title}", "",
        f"**Website:** {esc(data.get('website', 'Not supplied'))}",
        f"**Audit date:** {esc(data.get('audit_date', 'Not supplied'))}",
        f"**Scope:** {esc(data.get('scope', 'Not supplied'))}", "",
        "## Executive summary", "",
        esc(data.get("executive_summary", "Summary not supplied.")), "",
        "## Findings", "",
        "| Issue | Evidence | Impact | Recommendation | Priority |",
        "|---|---|---|---|---|",
    ]
    for index, finding in enumerate(findings, 1):
        missing = [key for key in REQUIRED if not finding.get(key)]
        if missing:
            lines.append(f"| Finding {index} | Incomplete: {esc(', '.join(missing))} | | | Needs evidence |")
            continue
        lines.append("| " + " | ".join(esc(finding[key]) for key in REQUIRED) + " |")
    lines.extend(["", "## Limitations", ""])
    limitations = data.get("limitations", [])
    lines.extend(f"- {esc(item)}" for item in limitations)
    if not limitations:
        lines.append("- None provided; verify scope and data coverage before distribution.")
    lines.extend(["", "## Methodology and sources", ""])
    sources = data.get("sources", [])
    lines.extend(f"- {esc(item)}" for item in sources)
    if not sources:
        lines.append("- No sources supplied.")
    lines.append("")
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON file containing audit metadata and findings")
    parser.add_argument("--title", default="SEO Audit Report")
    parser.add_argument("--output", type=Path, help="Output Markdown file; defaults to stdout")
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    report = build(data, args.title)
    if args.output:
        args.output.write_text(report, encoding="utf-8")
    else:
        print(report)

if __name__ == "__main__":
    main()
