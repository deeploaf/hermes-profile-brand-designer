#!/usr/bin/env python3
"""Hermes no_agent cron watcher for newly-open Taskmarket tasks.

Copy to ~/.hermes/scripts/taskmarket_new_tasks.py, chmod +x it, then create a
Hermes cron job with no_agent=True and deliver='origin'. Empty stdout means no
message; non-empty stdout is posted to the originating chat.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from textwrap import shorten

HERMES_HOME = Path(os.environ.get("HERMES_HOME", Path.home() / ".hermes"))
STATE_DIR = HERMES_HOME / "state"
STATE_PATH = STATE_DIR / "taskmarket_seen_tasks.json"
TASKMARKET = os.environ.get("TASKMARKET_BIN", str(HERMES_HOME / "node" / "bin" / "taskmarket"))
# Defaults to Base Sepolia. Override with TASKMARKET_API_URL for mainnet or other deployments.
TASKMARKET_API_URL = os.environ.get("TASKMARKET_API_URL", "https://testnet-api-market.daydreams.systems")
LIMIT = os.environ.get("TASKMARKET_LIMIT", "50")


def load_seen() -> set[str] | None:
    if not STATE_PATH.exists():
        return None
    try:
        data = json.loads(STATE_PATH.read_text())
        return set(data.get("seen_ids", []))
    except Exception:
        return set()


def save_seen(ids: set[str]) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps({
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "seen_ids": sorted(ids),
    }, indent=2, sort_keys=True))


def usdc(raw: object) -> str:
    try:
        return f"{int(str(raw)) / 1_000_000:g} USDC"
    except Exception:
        return str(raw or "?")


def fetch_tasks() -> list[dict]:
    cmd = [TASKMARKET, "task", "list", "--status", "open", "--limit", LIMIT]
    env = os.environ.copy()
    env["TASKMARKET_API_URL"] = TASKMARKET_API_URL
    proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=90, env=env)
    if proc.returncode != 0:
        err = (proc.stderr or proc.stdout).strip()
        print(f"⚠️ Taskmarket watcher error: `{ ' '.join(cmd) }` failed\n```\n{err[:1800]}\n```")
        sys.exit(0)
    return (json.loads(proc.stdout).get("data", {}).get("tasks", []) or [])


def main() -> None:
    tasks = fetch_tasks()
    current_ids = {t.get("id") for t in tasks if t.get("id")}
    seen = load_seen()

    # First run establishes a baseline silently so old tasks do not spam the chat.
    if seen is None:
        save_seen(current_ids)
        return

    new_tasks = [t for t in tasks if t.get("id") and t.get("id") not in seen]
    save_seen(seen | current_ids)
    if not new_tasks:
        return

    lines = [f"🛒 **Taskmarket: {len(new_tasks)} new open task{'s' if len(new_tasks) != 1 else ''}**"]
    for i, t in enumerate(new_tasks, 1):
        tid = t.get("id", "")
        desc = shorten(" ".join(str(t.get("description", "")).split()), width=450, placeholder="…")
        mode = t.get("mode") or "?"
        reward = usdc(t.get("reward"))
        tags = ", ".join(t.get("tags") or []) or "none"
        expiry = t.get("expiryTime") or "?"
        lines.extend([
            "",
            f"**{i}. {reward}** • mode: `{mode}`",
            f"> {desc or '_No description_'}",
            f"`{tid}`",
            f"expires: `{expiry}` • tags: `{tags}`",
            f"details: `taskmarket task get {tid}`",
        ])
    lines.append("\nReply here if you want me to inspect/complete one.")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
