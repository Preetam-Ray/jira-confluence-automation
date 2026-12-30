import argparse
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class CheckResult:
    name: str
    passed: bool
    detail: str


def has_heading(text: str, heading: str) -> bool:
    return re.search(rf"(?im)^#+\s+{re.escape(heading)}\b", text) is not None


def check_purpose_and_scope(text: str) -> CheckResult:
    if "instructions catalog" in text.lower():
        return CheckResult(
            "Clear purpose and scope",
            True,
            "This file explicitly serves as an instruction catalog.",
        )

    purpose_markers = (
        has_heading(text, "Purpose"),
        has_heading(text, "Purpose and Scope"),
        has_heading(text, "Scope"),
        bool(re.search(r"(?i)\bscope\s*:", text)),
        bool(re.search(r"(?i)\buse\b.{0,80}\bwhen\b", text)),
        bool(re.search(r"(?i)\b(?:purpose|objective|goal|workflow)\b", text)),
        bool(re.search(r"(?i)^[-*]\s+(?:use|read|validate|generate|create|update|keep|maintain)\b", text)),
    )
    passed = any(purpose_markers)
    detail = "An explicit or meaningful purpose/scope statement is present." if passed else "Missing a clear purpose or scope statement."
    return CheckResult("Clear purpose and scope", passed, detail)


def check_single_responsibility(path: Path, text: str) -> CheckResult:
    if path.name == "main.agent.md":
        passed = True
        detail = "This file is an instruction catalog, so multiple catalog entries are intentional."
        return CheckResult("Single Responsibility Principle", passed, detail)

    h1_count = len(re.findall(r"(?m)^#\s+", text))
    contradictory_title = bool(re.search(r"(?i)^#\s+.*\b(and|or)\b.*\b(and|or)\b", text))
    h2_count = len(re.findall(r"(?m)^##\s+", text))
    passed = h1_count <= 1 and h2_count <= 8 and not contradictory_title
    detail = "The file remains focused on one workflow or concern." if passed else "The file may contain multiple responsibilities or an unclear scope."
    return CheckResult("Single Responsibility Principle", passed, detail)


def check_explicit_io(path: Path, text: str) -> CheckResult:
    if path.name == "main.agent.md" or "instructions catalog" in text.lower():
        passed = True
        detail = "This is an instruction catalog; it references instruction files rather than defining executable inputs and outputs."
        return CheckResult("Explicit inputs and expected outputs", passed, detail)

    lower = text.lower()
    input_markers = (
        "input" in lower,
        "read " in lower,
        "pass " in lower,
        "parameter" in lower,
        "source" in lower,
        "facts supplied" in lower,
        "records" in lower,
        "csv" in lower,
    )
    output_markers = (
        "output" in lower,
        "result" in lower,
        "return " in lower,
        "report" in lower,
        "markdown" in lower,
        "generate" in lower,
        "write " in lower,
    )
    passed = any(input_markers) and any(output_markers)
    detail = "Both input and output/result expectations are identified." if passed else "Missing explicit input or expected output/result language."
    return CheckResult("Explicit inputs and expected outputs", passed, detail)


def check_execution_steps(path: Path, text: str) -> CheckResult:
    if path.name == "main.agent.md" or "instructions catalog" in text.lower():
        passed = True
        detail = "This is an instruction catalog; executable workflow steps are not required."
        return CheckResult("Clear execution steps", passed, detail)

    step_markers = (
        has_heading(text, "Processing steps"),
        has_heading(text, "Execution Steps"),
        has_heading(text, "Steps"),
        bool(re.search(r"(?im)^\s*(?:[-*]\s+)?(?:execute|run|read|process|parse|use|create|update|validate|check|follow|set|include|write|generate|require|return|avoid|state|keep|maintain|compare|document)\b", text)),
    )
    ordered_or_actionable = bool(re.search(r"(?m)^\s*(?:[-*]|\d+[.)])\s+\S", text))
    action_bullets = re.findall(
        r"(?im)^\s*[-*]\s+(?:[^.\n]*\b(?:read|use|execute|run|process|parse|create|update|validate|check|follow|set|include|write|generate|require|return|avoid|state|keep|maintain|compare|document)\b[^.\n]*)",
        text,
    )
    passed = (any(step_markers) and ordered_or_actionable) or len(action_bullets) >= 2
    detail = "Action-oriented execution steps are present." if passed else "Missing clear execution steps or actionable instructions."
    return CheckResult("Clear execution steps", passed, detail)


def check_error_handling(path: Path, text: str) -> CheckResult:
    if path.name == "main.agent.md" or "instructions catalog" in text.lower():
        passed = True
        detail = "This is an instruction catalog; executable error-handling behavior is not required."
        return CheckResult("Error handling and constraints", passed, detail)

    lower = text.lower()
    error_markers = (
        "error" in lower,
        "fail" in lower,
        "stop" in lower,
        "constraint" in lower,
        "do not" in lower,
        "never" in lower,
    )
    passed = sum(bool(marker) for marker in error_markers) >= 2
    detail = "Failure behavior and constraints are identified." if passed else "Missing clear error handling or constraint guidance."
    return CheckResult("Error handling and constraints", passed, detail)


def check_consistency(text: str) -> CheckResult:
    lower = text.lower()
    ambiguous_markers = (
        "maybe",
        "possibly",
        "as appropriate",
        "etc.",
        "wherever",
        "as needed",
        "if convenient",
    )
    found_ambiguous = [marker for marker in ambiguous_markers if marker in lower]
    found_contradictions = []
    for sentence in re.split(r"[.!?\n]+", lower):
        if re.search(r"\balways\b", sentence) and re.search(r"\bnever\b", sentence):
            found_contradictions.append("always/never within the same sentence")
    passed = not found_ambiguous and not found_contradictions
    if passed:
        detail = "No obvious ambiguity markers or conflicting directives were detected."
    else:
        findings = []
        if found_ambiguous:
            findings.append("ambiguous markers: " + ", ".join(found_ambiguous))
        if found_contradictions:
            findings.append("potential contradictory directive pairs detected")
        detail = "; ".join(findings) + "."
    return CheckResult("No contradictory or ambiguous instructions", passed, detail)


def validate_file(path: Path) -> tuple[str, list[CheckResult], str | None]:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return path.name, [], f"Unable to read file: {exc}"

    checks = (
        check_purpose_and_scope(text),
        check_single_responsibility(path, text),
        check_explicit_io(path, text),
        check_execution_steps(path, text),
        check_error_handling(path, text),
        check_consistency(text),
    )
    return path.name, list(checks), None


def status_mark(passed: bool) -> str:
    return "PASS" if passed else "FAIL"


def build_report(files: Iterable[Path], output_path: Path) -> str:
    file_results = [validate_file(path) for path in files]
    passed_files = 0
    failed_files = 0
    read_errors = 0
    total_checks = 0
    passed_checks = 0

    lines = [
        "# Instruction File Bulk Validation Report",
        "",
        "## Summary",
        "",
    ]

    for name, checks, error in file_results:
        if error:
            read_errors += 1
        elif all(check.passed for check in checks):
            passed_files += 1
        else:
            failed_files += 1
        total_checks += len(checks)
        passed_checks += sum(check.passed for check in checks)

    lines.extend(
        [
            f"- Files processed: {len(file_results)}",
            f"- Files passing all checks: {passed_files}",
            f"- Files with findings: {failed_files}",
            f"- File read errors: {read_errors}",
            f"- Individual checks passed: {passed_checks}/{total_checks}",
            "",
            "## Results",
            "",
        ]
    )

    for name, checks, error in file_results:
        lines.extend([f"### {name}", ""])
        if error:
            lines.extend(["- **OVERALL:** ERROR", f"- {error}", ""])
            continue
        overall = "PASS" if all(check.passed for check in checks) else "FAIL"
        lines.append(f"- **OVERALL:** {overall}")
        for check in checks:
            lines.append(f"- **{status_mark(check.passed)}** {check.name}: {check.detail}")
        lines.append("")

    lines.extend(
        [
            "## Checklist",
            "",
            "- Clear purpose and scope",
            "- Single Responsibility Principle",
            "- Explicit inputs and expected outputs",
            "- Clear execution steps",
            "- Error handling and constraints",
            "- No contradictory or ambiguous instructions",
            "",
            f"Report: `{output_path.as_posix()}`",
            "",
        ]
    )
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    repo_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Bulk validate instruction files deterministically.")
    parser.add_argument(
        "--instructions",
        type=Path,
        default=repo_root / "instructions",
        help="Directory containing .agent.md files.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=repo_root / "reports" / "instruction-validation-report.md",
        help="Consolidated Markdown report path.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    instructions_dir = args.instructions.resolve()
    output_path = args.output.resolve()

    if not instructions_dir.is_dir():
        print(f"Instructions directory not found: {instructions_dir}")
        return 1

    files = sorted(instructions_dir.glob("*.agent.md"), key=lambda path: path.name.lower())
    report = build_report(files, output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report, encoding="utf-8")
    print(f"Processed {len(files)} instruction files.")
    print(f"Report written to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
