#!/usr/bin/env python3
"""Read-only release gate for MOTOPUNK 1749 - The King's Gambit.

Counts PASS/FAIL assertions in the six retained reports, parses the Windows
build report, hashes the shipped set, and writes a JSON manifest.

Exit codes:
  0  no FAIL lines, no build errors, and warnings <= --max-warnings
  1  gate failed (failing assertion, build error, or too many warnings)
  2  a required file is missing

Usage:
  python release_gate.py --project-root <project> [--build-dir Builds/KingsGambitDevelopment]
                         [--out dev/KINGS_GAMBIT_MANIFEST.json] [--max-warnings 0]
"""

from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import re
import sys
from pathlib import Path

REPORTS = [
    ("fate", "dev/kings-gambit/FATE_FOUNDATION_QA.txt"),
    ("weapon_fixtures", "dev/kings-gambit/WEAPON_FIXTURES_QA.txt"),
    ("campaign_editor", "dev/campaign-rpg/CAMPAIGN_EDITOR_QA.txt"),
    ("story_map", "dev/story-atlas/STORY_MAP_QA.txt"),
    ("standalone", "{build}/QA/CAMPAIGN_STANDALONE_QA.txt"),
    ("creation_interface", "{build}/QA/CREATION_INTERFACE_QA.txt"),
]

JSON_GLOBS = [
    "Assets/Resources/StoryAtlas/*.json",
    "Assets/Resources/CopperLane/*.json",
]

FAIL_ASSERTION = re.compile(r"^FAIL (?!System\.Exception:)(.+)$", re.MULTILINE)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def count_assertions(text: str) -> tuple[int, int, list[str]]:
    passes = len(re.findall(r"^PASS ", text, re.MULTILINE))
    fails = len(re.findall(r"^FAIL ", text, re.MULTILINE))
    assertions = [m.group(1).strip() for m in FAIL_ASSERTION.finditer(text)]
    return passes, fails, assertions


def parse_build_report(path: Path) -> dict:
    data = {"result": None, "errors": None, "warnings": None, "warning_lines": []}
    for line in read_text(path).splitlines():
        stripped = line.strip()
        for key in ("Result", "Errors", "Warnings"):
            prefix = f"{key}:"
            if stripped.startswith(prefix):
                value = stripped[len(prefix):].strip()
                data[key.lower()] = value if key == "Result" else int(value)
        if stripped.startswith("Warning:"):
            data["warning_lines"].append(stripped)
    return data


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only release gate and manifest.")
    parser.add_argument("--project-root", required=True, type=Path)
    parser.add_argument("--build-dir", default="Builds/KingsGambitDevelopment")
    parser.add_argument("--out", default="dev/KINGS_GAMBIT_MANIFEST.json", type=Path)
    parser.add_argument("--max-warnings", default=0, type=int)
    args = parser.parse_args()

    root = args.project_root.resolve()
    build = (root / args.build_dir).resolve()
    build_report_path = root / "dev/WINDOWS_BUILD_REPORT.txt"

    missing = []
    reports = []
    total_pass = total_fail = 0
    for name, relative in REPORTS:
        path = (root / relative.format(build=args.build_dir)).resolve()
        if not path.is_file():
            missing.append(str(path))
            continue
        text = read_text(path)
        passes, fails, failing_assertions = count_assertions(text)
        total_pass += passes
        total_fail += fails
        reports.append(
            {
                "name": name,
                "path": str(path),
                "bytes": path.stat().st_size,
                "pass": passes,
                "fail": fails,
                "failing_assertions": failing_assertions,
            }
        )

    if not build_report_path.is_file():
        missing.append(str(build_report_path))
        build_data = {}
    else:
        build_data = parse_build_report(build_report_path)

    exe = build / "Motopunk1749.exe"
    managed = build / "Motopunk1749_Data/Managed/Assembly-CSharp.dll"
    hash_targets = [exe, managed, build_report_path] + [
        (root / relative.format(build=args.build_dir)).resolve() for _, relative in REPORTS
    ]
    for pattern in JSON_GLOBS:
        hash_targets.extend(sorted(root.glob(pattern)))

    hashes = []
    for path in hash_targets:
        if path.is_file():
            hashes.append(
                {"path": str(path), "bytes": path.stat().st_size, "sha256": sha256(path)}
            )

    reasons = []
    if missing:
        reasons.append(f"missing required files: {len(missing)}")
    if build_data.get("errors"):
        reasons.append(f"build errors: {build_data['errors']}")
    if total_fail:
        reasons.append(f"failing assertions: {total_fail}")
    warnings = build_data.get("warnings")
    if isinstance(warnings, int) and warnings > args.max_warnings:
        reasons.append(f"warnings {warnings} exceed max {args.max_warnings}")

    manifest = {
        "generated_at": _dt.datetime.now(_dt.timezone.utc).isoformat(),
        "project_root": str(root),
        "build_dir": str(build),
        "build_report": build_data,
        "reports": reports,
        "totals": {"pass": total_pass, "fail": total_fail},
        "hashes": hashes,
        "missing": missing,
        "verdict": {"ok": not reasons, "reasons": reasons},
        "rule": "A missing report, a FAIL line, a build error, or excess warnings fails the gate.",
    }

    out_path = (root / args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(json.dumps({"ok": not reasons, "pass": total_pass, "fail": total_fail,
                      "warnings": warnings, "reasons": reasons, "manifest": str(out_path)}, indent=2))
    return 0 if not reasons else (2 if missing else 1)


if __name__ == "__main__":
    sys.exit(main())
