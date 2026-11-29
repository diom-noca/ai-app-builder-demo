#!/usr/bin/env python3
"""Record a vendor review decision from the fictional sample queue."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "demo" / "sample-data" / "sample.json"
OUTPUT = ROOT / "demo" / "output"


def dump(payload: dict) -> str:
    return json.dumps(payload, indent=2) + "\n"


def load() -> dict:
    return json.loads(SAMPLE.read_text())


def write_queue(data: dict) -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    queue = {
        "app": data["app"],
        "submissions": [
            {
                "id": item["id"],
                "company": item["company"],
                "country": item["country"],
                "submitted": item["submitted"],
                "documents": item["documents"],
                "status": item["status"],
            }
            for item in data["submissions"]
        ],
    }
    (OUTPUT / "queue.json").write_text(dump(queue))
    print("wrote demo/output/queue.json")


def write_review(data: dict, action: str, submission_id: str) -> None:
    match = next((item for item in data["submissions"] if item["id"] == submission_id), None)
    if match is None:
        ids = ", ".join(item["id"] for item in data["submissions"])
        print(f"Unknown submission. Use one of: {ids}", file=sys.stderr)
        raise SystemExit(1)
    record = {
        "id": match["id"],
        "company": match["company"],
        "action": action,
        "documents": match["documents"],
    }
    OUTPUT.mkdir(parents=True, exist_ok=True)
    path = OUTPUT / "reviews.json"
    reviews = json.loads(path.read_text()) if path.exists() else []
    reviews.append(record)
    path.write_text(json.dumps(reviews, indent=2) + "\n")
    print(f"wrote demo/output/reviews.json ({action} {submission_id})")


def main() -> None:
    data = load()
    write_queue(data)
    if len(sys.argv) == 1:
        return
    if len(sys.argv) != 3 or sys.argv[1] not in {"approve", "request-changes"}:
        print("Usage: python3 scripts/review_app.py [approve|request-changes <id>]", file=sys.stderr)
        raise SystemExit(1)
    write_review(data, sys.argv[1], sys.argv[2])


if __name__ == "__main__":
    main()
