#!/usr/bin/env python3
"""Keep a local, append-only listening scorecard for virtual instruments."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", default="~/.musinique/instrument-grades.json", type=Path)
    actions = parser.add_subparsers(dest="command", required=True)
    log = actions.add_parser("record", help="Record one listener's grade for one render.")
    for name in ("test", "listener", "instrument", "preset", "grade"):
        log.add_argument("--" + name, required=True)
    log.add_argument("--audio", type=Path)
    log.add_argument("--notes", default="")
    actions.add_parser("list", help="Show saved grades.")
    args = parser.parse_args()
    path = args.ledger.expanduser()
    data = json.loads(path.read_text()) if path.exists() else {"version": 1, "entries": []}
    if args.command == "list":
        for e in data["entries"]:
            print(f"{e.get('grade') or 'ungraded'}  {e['instrument']}  [{e.get('test') or e.get('id')}]  {e.get('notes') or e.get('verdict') or ''}")
        if not data["entries"]:
            print("No grades yet.")
        return
    entry = {k: getattr(args, k) for k in ("test", "listener", "instrument", "preset", "grade", "notes")}
    entry["recorded_at_utc"] = datetime.now(timezone.utc).isoformat()
    if args.audio:
        with args.audio.open("rb") as f:
            entry["render_sha256"] = hashlib.file_digest(f, "sha256").hexdigest()
        entry["render_filename"] = args.audio.name
    data["entries"].append(entry)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
        tmp = Path(f.name)
    os.replace(tmp, path)
    print(f"Saved {entry['grade']} for {entry['instrument']} ({entry['test']}).")


if __name__ == "__main__":
    main()
