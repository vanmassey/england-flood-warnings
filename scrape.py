#!/usr/bin/env python3
"""Snapshot current Environment Agency flood warnings for England."""

import json
from pathlib import Path
import sys
from urllib.error import URLError
from urllib.request import Request, urlopen


SOURCE = "https://environment.data.gov.uk/flood-monitoring/id/floods"
OUTPUT = Path(__file__).parent / "data" / "latest.json"


def fetch_json(url):
    request = Request(url, headers={"Accept": "application/json", "User-Agent": "england-flood-warnings/1.0"})
    try:
        with urlopen(request, timeout=30) as response:
            data = response.read(20 * 1024 * 1024 + 1)
    except (URLError, TimeoutError) as exc:
        raise RuntimeError(f"could not fetch Environment Agency API: {exc}") from exc
    if len(data) > 20 * 1024 * 1024:
        raise ValueError("response exceeds 20 MiB")
    return json.loads(data)


def normalize(payload):
    items = payload.get("items")
    if not isinstance(items, list):
        raise ValueError("Environment Agency response has no items list")
    warnings = []
    for item in items:
        level = item.get("severityLevel")
        if level is not None and int(level) >= 4:
            continue
        area = item.get("floodArea") or {}
        warnings.append(
            {
                "id": item.get("@id"),
                "description": item.get("description"),
                "message": item.get("message"),
                "severity": item.get("severity"),
                "severity_level": level,
                "raised": item.get("timeRaised"),
                "updated": item.get("timeMessageChanged") or item.get("timeStatusChanged"),
                "area": area.get("notation"),
                "county": area.get("county"),
                "river_or_sea": area.get("riverOrSea"),
            }
        )
    warnings.sort(key=lambda warning: warning["id"] or "")
    return {"source": SOURCE, "warnings": warnings}


def main():
    try:
        snapshot = normalize(fetch_json(SOURCE))
        OUTPUT.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"england-flood-warnings: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {len(snapshot['warnings'])} active warnings to {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
