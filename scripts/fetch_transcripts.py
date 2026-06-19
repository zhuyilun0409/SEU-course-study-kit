#!/usr/bin/env python3
"""Fetch authorized transcript JSON from a configurable HTTPS endpoint."""

from __future__ import annotations

import argparse
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


def curl_template(path: Path) -> tuple[str, dict[str, str]]:
    text = path.read_text(encoding="utf-8", errors="replace").replace("^\n", " ").replace('^"', '"')
    url_match = re.search(r'curl\s+(?:-[A-Za-z]\s+)*["\']([^"\']+)["\']', text, re.I)
    if not url_match:
        raise ValueError("request template does not contain a cURL URL")
    headers = {name.strip(): value.strip() for name, value in re.findall(r'-H\s+["\']([^:"\']+):\s*([^"\']*)["\']', text)}
    cookie = re.search(r'-b\s+["\']([^"\']+)["\']', text)
    if cookie:
        headers["Cookie"] = cookie.group(1)
    return url_match.group(1), headers


def ids_from_file(path: Path) -> list[str]:
    if path.suffix.lower() == ".json":
        value = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(value, list):
            return [str(x.get("id", x) if isinstance(x, dict) else x) for x in value]
        for key in ("ids", "videos", "items", "data"):
            if isinstance(value.get(key), list):
                return [str(x.get("id", x) if isinstance(x, dict) else x) for x in value[key]]
        raise ValueError("JSON must be a list or contain ids/videos/items/data")
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def text_fragments(value: object, field: str) -> list[str]:
    found: list[str] = []
    if isinstance(value, dict):
        if isinstance(value.get(field), str):
            found.append(value[field])
        for child in value.values():
            found.extend(text_fragments(child, field))
    elif isinstance(value, list):
        for child in value:
            found.extend(text_fragments(child, field))
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ids-file", required=True, type=Path)
    parser.add_argument("--url-template", required=True, help="HTTPS URL containing {id}")
    parser.add_argument("--request-template", required=True, type=Path, help="Browser-copied cURL request")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--text-field", default="res", help="Transcript text field searched recursively")
    parser.add_argument("--delay", type=float, default=0.5)
    parser.add_argument("--dry-run", action="store_true", help="Check configuration without sending requests")
    args = parser.parse_args()

    if "{id}" not in args.url_template:
        raise SystemExit("--url-template must contain {id}")
    original_url, headers = curl_template(args.request_template)
    configured = urllib.parse.urlparse(args.url_template.format(id="sample"))
    original = urllib.parse.urlparse(original_url)
    if configured.scheme != "https" or configured.hostname != original.hostname:
        raise SystemExit("URL template must use HTTPS and match the copied request host")
    ids = ids_from_file(args.ids_file)
    if not ids:
        raise SystemExit("No ids found")
    if args.dry_run:
        print(f"READY: {len(ids)} ids for {configured.hostname}; no request sent")
        return 0

    args.output.mkdir(parents=True, exist_ok=True)
    raw_dir = args.output / "raw"
    raw_dir.mkdir(exist_ok=True)
    manifest, combined = [], []
    safe_headers = {k: v for k, v in headers.items() if k.lower() not in {"content-length", "host"}}
    for index, item_id in enumerate(ids, 1):
        url = args.url_template.format(id=urllib.parse.quote(item_id, safe=""))
        try:
            request = urllib.request.Request(url, headers=safe_headers)
            with urllib.request.urlopen(request, timeout=30) as response:
                body = response.read()
            target = raw_dir / f"{item_id}.json"
            target.write_bytes(body)
            payload = json.loads(body.decode("utf-8"))
            fragments = text_fragments(payload, args.text_field)
            combined.append(f"\n===== ITEM {item_id} =====\n" + "\n".join(fragments))
            manifest.append({"id": item_id, "status": "ok", "fragments": len(fragments)})
            print(f"[{index}/{len(ids)}] {item_id}: ok")
        except (urllib.error.URLError, json.JSONDecodeError, OSError) as exc:
            manifest.append({"id": item_id, "status": "error", "error": str(exc)})
            print(f"[{index}/{len(ids)}] {item_id}: failed")
        if index < len(ids):
            time.sleep(max(args.delay, 0))
    (args.output / "transcripts.txt").write_text("\n".join(combined), encoding="utf-8")
    (args.output / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    failed = sum(item["status"] == "error" for item in manifest)
    print(f"Finished: {len(ids) - failed} succeeded, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
