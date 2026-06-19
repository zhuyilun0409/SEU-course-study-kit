#!/usr/bin/env python3
"""Build a normalized text corpus and manifest from mixed course files."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path


SUPPORTED = {".txt", ".md", ".json", ".csv", ".tsv", ".docx", ".pptx", ".pdf"}
SENSITIVE = ("cookie", "token", "secret", "credential", "request", ".env")


def plain_file(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def json_file(path: Path) -> str:
    value = json.loads(plain_file(path))
    return json.dumps(value, ensure_ascii=False, indent=2)


def table_file(path: Path) -> str:
    delimiter = "\t" if path.suffix.lower() == ".tsv" else ","
    with path.open(encoding="utf-8-sig", errors="replace", newline="") as handle:
        return "\n".join(" | ".join(row) for row in csv.reader(handle, delimiter=delimiter))


def office_file(path: Path) -> str:
    targets = ("word/document.xml",) if path.suffix.lower() == ".docx" else ()
    with zipfile.ZipFile(path) as archive:
        names = targets or tuple(
            sorted(n for n in archive.namelist() if n.startswith("ppt/slides/slide") and n.endswith(".xml"))
        )
        chunks: list[str] = []
        for name in names:
            root = ET.fromstring(archive.read(name))
            text = [node.text for node in root.iter() if node.text]
            chunks.append("\n".join(text))
        return "\n\n".join(chunks)


def pdf_file(path: Path) -> str:
    command = shutil.which("pdftotext")
    if not command:
        raise RuntimeError("pdftotext is not installed")
    with tempfile.TemporaryDirectory() as temp:
        output = Path(temp) / "content.txt"
        result = subprocess.run(
            [command, "-layout", str(path), str(output)], capture_output=True, text=True, check=False
        )
        if result.returncode:
            raise RuntimeError(result.stderr.strip() or "pdftotext failed")
        return output.read_text(encoding="utf-8", errors="replace")


def extract(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix in {".txt", ".md"}:
        return plain_file(path)
    if suffix == ".json":
        return json_file(path)
    if suffix in {".csv", ".tsv"}:
        return table_file(path)
    if suffix in {".docx", ".pptx"}:
        return office_file(path)
    if suffix == ".pdf":
        return pdf_file(path)
    raise RuntimeError("unsupported file type")


def discover(inputs: list[Path], output: Path, include_sensitive: bool) -> list[Path]:
    found: set[Path] = set()
    output_resolved = output.resolve()
    for item in inputs:
        candidates = item.rglob("*") if item.is_dir() else [item]
        for path in candidates:
            if not path.is_file() or path.suffix.lower() not in SUPPORTED:
                continue
            resolved = path.resolve()
            if output_resolved == resolved or output_resolved in resolved.parents:
                continue
            lowered = path.name.lower()
            if not include_sensitive and any(term in lowered for term in SENSITIVE):
                continue
            if any(part.startswith(".") for part in path.parts):
                continue
            found.add(resolved)
    return sorted(found, key=lambda p: str(p).lower())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path, help="Files or directories to ingest")
    parser.add_argument("--output", type=Path, required=True, help="Output directory")
    parser.add_argument("--include-sensitive", action="store_true", help="Disable filename safety filter")
    args = parser.parse_args()

    args.output.mkdir(parents=True, exist_ok=True)
    records, chunks = [], []
    for path in discover(args.inputs, args.output, args.include_sensitive):
        record = {"path": str(path), "extension": path.suffix.lower()}
        try:
            text = extract(path).strip()
            record.update(
                status="ok",
                characters=len(text),
                sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            )
            chunks.append(f"\n===== SOURCE: {path} =====\n{text}\n")
        except Exception as exc:  # Continue so one damaged file does not lose the corpus.
            record.update(status="error", error=str(exc))
        records.append(record)

    (args.output / "corpus.txt").write_text("".join(chunks), encoding="utf-8")
    manifest = {"files": records, "ok": sum(r["status"] == "ok" for r in records), "total": len(records)}
    (args.output / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Corpus built: {manifest['ok']}/{manifest['total']} files")
    return 0 if manifest["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
