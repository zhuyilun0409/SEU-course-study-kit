#!/usr/bin/env python3
"""Validate exam section counts, scores, and answer-key coverage."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


MARKER = re.compile(r"<!--\s*exam-section:([a-z0-9_-]+)\s*-->")
QUESTION = re.compile(r"^\s*(\d+)[.)、]\s+\S")


def exam_counts(text: str) -> dict[str, list[int]]:
    result: dict[str, list[int]] = {}
    current = None
    for line in text.splitlines():
        marker = MARKER.search(line)
        if marker:
            current = marker.group(1)
            result.setdefault(current, [])
            continue
        if current:
            match = QUESTION.match(line)
            if match:
                result[current].append(int(match.group(1)))
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exam", required=True, type=Path)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--answers", type=Path)
    args = parser.parse_args()

    config = json.loads(args.config.read_text(encoding="utf-8"))
    sections = config.get("sections", [])
    errors: list[str] = []
    ids = [s.get("id") for s in sections]
    if len(ids) != len(set(ids)):
        errors.append("section ids must be unique")
    calculated = sum(s.get("count", 0) * s.get("points_each", 0) for s in sections)
    if calculated != config.get("total_points"):
        errors.append(f"configured sections total {calculated}, expected {config.get('total_points')}")

    counts = exam_counts(args.exam.read_text(encoding="utf-8"))
    for extra in sorted(set(counts) - set(ids)):
        errors.append(f"unexpected exam section: {extra}")
    answers = json.loads(args.answers.read_text(encoding="utf-8")) if args.answers else {}
    for section in sections:
        section_id, expected = section["id"], section["count"]
        numbers = counts.get(section_id)
        if numbers is None:
            errors.append(f"missing exam section: {section_id}")
            continue
        wanted = list(range(1, expected + 1))
        if numbers != wanted:
            errors.append(f"{section_id}: question numbers {numbers}, expected {wanted}")
        if section.get("answer_required"):
            supplied = answers.get(section_id)
            if not isinstance(supplied, dict):
                errors.append(f"{section_id}: missing answer-key object")
            else:
                keys = sorted(supplied, key=lambda value: int(value) if str(value).isdigit() else 10**9)
                expected_keys = [str(n) for n in wanted]
                if keys != expected_keys:
                    errors.append(f"{section_id}: answer keys {keys}, expected {expected_keys}")
                if section.get("rubric_required") and any(not supplied.get(key) for key in expected_keys):
                    errors.append(f"{section_id}: every answer/rubric must be non-empty")

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"PASS: {len(sections)} sections, {calculated} points")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
