from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Component:
    name: str
    kind: str
    description: str


@dataclass(frozen=True)
class AnalysisReport:
    project_name: str
    components: list[Component]
    calls: list[dict[str, str]]
    data_access: list[dict[str, str]]
    business_rules: list[dict[str, str]]
    risks: list[dict[str, str]]


KIND_BY_SUFFIX = {
    ".nsp": "Program",
    ".nss": "Subprogram",
    ".nsd": "Data definition",
}
ORDER_BY_SUFFIX = {".nsp": 0, ".nss": 1, ".nsd": 2}

CALL_RE = re.compile(r"CALLNAT\s+'([^']+)'", re.IGNORECASE)
DATA_RE = re.compile(r"\b(READ|FIND|UPDATE|STORE|DELETE)\s+([A-Z0-9_-]+)", re.IGNORECASE)
IF_RE = re.compile(r"^\s*IF\s+(.+)$", re.IGNORECASE)
ACTION_RE = re.compile(r"^\s*(MOVE|COMPUTE|CALLNAT|UPDATE|STORE|DELETE|ESCAPE)\b(.+)$", re.IGNORECASE)
HARDCODED_RE = re.compile(r"'.+'|\b\d{4,}\b")


def analyze_project(project_path: Path | str) -> AnalysisReport:
    root = Path(project_path)
    files = sorted(
        (path for path in root.iterdir() if path.suffix.lower() in KIND_BY_SUFFIX),
        key=lambda path: (ORDER_BY_SUFFIX[path.suffix.lower()], path.name),
    )
    components = [_component_for(path) for path in files]
    calls: list[dict[str, str]] = []
    data_access: list[dict[str, str]] = []
    business_rules: list[dict[str, str]] = []
    risks: list[dict[str, str]] = []

    for path in files:
        program = path.stem
        lines = path.read_text(encoding="utf-8").splitlines()
        calls.extend(_extract_calls(program, lines))
        data_access.extend(_extract_data_access(program, lines))
        rules = _extract_business_rules(program, lines)
        business_rules.extend(rules)
        risks.extend(_extract_risks(rules))

    return AnalysisReport(root.name, components, calls, data_access, business_rules, risks)


def render_markdown_report(report: AnalysisReport) -> str:
    lines = [
        f"# Legacy Modernization Analysis: {report.project_name}",
        "",
        "## Public-Safety Note",
        "",
        "This analysis is generated from synthetic legacy-style source files. It is designed for public portfolio demonstration and does not contain private product code, customer data, or internal architecture.",
        "",
        "## Component Inventory",
        "",
        "| Component | Type | Description |",
        "| --- | --- | --- |",
    ]
    lines.extend(f"| `{item.name}` | {item.kind} | {item.description} |" for item in report.components)
    lines.extend(["", "## Call Graph", "", "```mermaid", "graph TD"])
    lines.extend(f"  {item['caller']} --> {item['callee']}" for item in report.calls)
    if not report.calls:
        lines.append("  NoCalls[No inter-program calls detected]")
    lines.extend(["```", "", "## Data Access", ""])
    lines.extend(_dict_table(report.data_access, ["program", "operation", "target"]))
    lines.extend(["", "## Business Rules", ""])
    lines.extend(_dict_table(report.business_rules, ["program", "condition", "action"]))
    lines.extend(["", "## Risk Register", ""])
    lines.extend(_dict_table(report.risks, ["program", "risk", "detail"]))
    return "\n".join(lines) + "\n"


def report_to_json(report: AnalysisReport) -> str:
    return json.dumps(asdict(report), indent=2)


def _component_for(path: Path) -> Component:
    kind = KIND_BY_SUFFIX[path.suffix.lower()]
    first_comment = next(
        (line.lstrip("* ").strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip().startswith("*")),
        "Synthetic legacy-style artifact.",
    )
    return Component(path.name, kind, first_comment)


def _extract_calls(program: str, lines: Iterable[str]) -> list[dict[str, str]]:
    return [{"caller": program, "callee": match.group(1)} for line in lines for match in CALL_RE.finditer(line)]


def _extract_data_access(program: str, lines: Iterable[str]) -> list[dict[str, str]]:
    access: list[dict[str, str]] = []
    for line in lines:
        match = DATA_RE.search(line)
        if match:
            access.append({"program": program, "operation": match.group(1).upper(), "target": match.group(2)})
    return access


def _extract_business_rules(program: str, lines: list[str]) -> list[dict[str, str]]:
    rules: list[dict[str, str]] = []
    for index, line in enumerate(lines):
        condition = IF_RE.match(line)
        if not condition:
            continue
        action = _next_action(lines[index + 1 :])
        if action:
            rules.append({"program": program, "condition": f"IF {condition.group(1).strip()}", "action": action})
    return rules


def _next_action(lines: Iterable[str]) -> str:
    fallback = ""
    for line in lines:
        if line.strip().upper().startswith("END-IF"):
            return fallback
        action = ACTION_RE.match(line)
        if action:
            rendered = f"{action.group(1).upper()}{action.group(2).rstrip()}"
            if action.group(1).upper() != "CALLNAT":
                return rendered
            fallback = rendered
    return fallback


def _extract_risks(rules: Iterable[dict[str, str]]) -> list[dict[str, str]]:
    risks: list[dict[str, str]] = []
    for rule in rules:
        if HARDCODED_RE.search(rule["condition"]):
            risks.append(
                {
                    "program": rule["program"],
                    "risk": "Hard-coded business value",
                    "detail": rule["condition"],
                }
            )
    return risks


def _dict_table(rows: list[dict[str, str]], columns: list[str]) -> list[str]:
    lines = ["| " + " | ".join(columns) + " |", "| " + " | ".join("---" for _ in columns) + " |"]
    if not rows:
        lines.append("| " + " | ".join("None" for _ in columns) + " |")
        return lines
    lines.extend("| " + " | ".join(row[column] for column in columns) + " |" for row in rows)
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze synthetic legacy-style source files.")
    parser.add_argument("project_path", type=Path, help="Directory containing synthetic legacy files.")
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of Markdown.")
    args = parser.parse_args()

    report = analyze_project(args.project_path)
    print(report_to_json(report) if args.json else render_markdown_report(report))


if __name__ == "__main__":
    main()
