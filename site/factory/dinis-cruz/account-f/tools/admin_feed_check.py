#!/usr/bin/env python3
"""Check admin-feed.json against the promptugal.admin.feed/v1 shape and count its entries.

Usage: python3 -I admin_feed_check.py <path to admin-feed.json>
Exit 0 when the file passes, 1 when it does not. Status only: the feed must hold
no prompt text, transcript, key or token, so unknown fields are refused.
"""
import json
import re
import sys

SCHEMA = "promptugal.admin.feed/v1"
TOP = {"schema", "generated_at", "source", "sessions", "triggers_without_session"}
SESSION = {"id", "name", "status_bucket", "updated_at", "context_percent", "wakes"}
WAKE = {"trigger_id", "cron", "enabled", "next_run_at", "last_fired_at", "last_run_status"}
TIME = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?Z$")
SECRET = re.compile(r"(sk-ant-|ghp_|github_pat_|BEGIN [A-Z ]*PRIVATE KEY|xox[bp]-)")


def check(feed):
    errors = []

    def err(where, msg):
        errors.append(f"{where}: {msg}")

    def is_time(v, nullable=False):
        return (v is None and nullable) or (isinstance(v, str) and bool(TIME.match(v)))

    def check_wake(w, where):
        if not isinstance(w, dict):
            return err(where, "not an object")
        if set(w) != WAKE:
            err(where, f"keys {sorted(set(w) ^ WAKE)} differ from the shape")
        if not (isinstance(w.get("trigger_id"), str) and w["trigger_id"].startswith("trig_")):
            err(where, "trigger_id must start with trig_")
        if not isinstance(w.get("cron"), str):
            err(where, "cron must be a string (empty for a one-shot)")
        if not isinstance(w.get("enabled"), bool):
            err(where, "enabled must be true or false")
        if not is_time(w.get("next_run_at"), True):
            err(where, "next_run_at must be a UTC time or null")
        if not is_time(w.get("last_fired_at"), True):
            err(where, "last_fired_at must be a UTC time or null")
        s = w.get("last_run_status")
        if s is not None and not (isinstance(s, str) and s.startswith("ROUTINE_RUN_STATUS_")):
            err(where, "last_run_status must be a ROUTINE_RUN_STATUS_ value or null")

    if not isinstance(feed, dict):
        return ["top: not an object"]
    if set(feed) != TOP:
        err("top", f"keys {sorted(set(feed) ^ TOP)} differ from the shape")
    if feed.get("schema") != SCHEMA:
        err("schema", f"must be {SCHEMA}")
    if not is_time(feed.get("generated_at")):
        err("generated_at", "must be a UTC time")
    if not isinstance(feed.get("source"), str) or not feed.get("source"):
        err("source", "must be a non-empty string")

    sessions = feed.get("sessions")
    if not isinstance(sessions, list):
        err("sessions", "must be a list")
        sessions = []
    seen = set()
    for i, s in enumerate(sessions):
        where = f"sessions[{i}]"
        if not isinstance(s, dict):
            err(where, "not an object")
            continue
        if set(s) != SESSION:
            err(where, f"keys {sorted(set(s) ^ SESSION)} differ from the shape")
        sid = s.get("id")
        if not (isinstance(sid, str) and sid.startswith("session_")):
            err(where, "id must start with session_")
        elif sid in seen:
            err(where, f"duplicate id {sid}")
        seen.add(sid)
        if not isinstance(s.get("name"), str):
            err(where, "name must be a string")
        if not (isinstance(s.get("status_bucket"), str) and s["status_bucket"].startswith("SESSION_STATUS_BUCKET_")):
            err(where, "status_bucket must be a SESSION_STATUS_BUCKET_ value")
        if not is_time(s.get("updated_at")):
            err(where, "updated_at must be a UTC time")
        cp = s.get("context_percent")
        if cp is not None and not (isinstance(cp, (int, float)) and not isinstance(cp, bool) and 0 <= cp <= 100):
            err(where, "context_percent must be null or a number from 0 to 100")
        wakes = s.get("wakes")
        if not isinstance(wakes, list):
            err(where, "wakes must be a list")
            wakes = []
        for j, w in enumerate(wakes):
            check_wake(w, f"{where}.wakes[{j}]")
    names = [s.get("name", "").lower() for s in sessions if isinstance(s, dict)]
    if names != sorted(names):
        err("sessions", "must be sorted by name")

    orphans = feed.get("triggers_without_session")
    if not isinstance(orphans, list):
        err("triggers_without_session", "must be a list")
        orphans = []
    for j, w in enumerate(orphans):
        check_wake(w, f"triggers_without_session[{j}]")

    all_ids = [w.get("trigger_id") for s in sessions if isinstance(s, dict)
               for w in (s.get("wakes") or []) if isinstance(w, dict)]
    all_ids += [w.get("trigger_id") for w in orphans if isinstance(w, dict)]
    dup = {t for t in all_ids if all_ids.count(t) > 1}
    if dup:
        err("triggers", f"trigger listed twice: {sorted(dup)}")

    if SECRET.search(json.dumps(feed)):
        err("content", "something shaped like a key or token is present")
    return errors


def counts(feed):
    sessions = feed.get("sessions", [])
    orphans = feed.get("triggers_without_session", [])
    wakes = [w for s in sessions for w in s.get("wakes", [])] + list(orphans)
    return {
        "sessions": len(sessions),
        "sessions_with_wakes": sum(1 for s in sessions if s.get("wakes")),
        "sessions_with_enabled_wake": sum(1 for s in sessions if any(w.get("enabled") for w in s.get("wakes", []))),
        "sessions_with_context": sum(1 for s in sessions if s.get("context_percent") is not None),
        "sessions_over_50_percent": sum(1 for s in sessions if (s.get("context_percent") or 0) > 50),
        "triggers": len(wakes),
        "triggers_enabled": sum(1 for w in wakes if w.get("enabled")),
        "triggers_disabled": sum(1 for w in wakes if not w.get("enabled")),
        "triggers_without_session": len(orphans),
        "triggers_without_session_enabled": sum(1 for w in orphans if w.get("enabled")),
    }


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip().splitlines()[2])
        return 2
    with open(argv[1]) as f:
        feed = json.load(f)
    errors = check(feed)
    for e in errors:
        print("FAIL", e)
    if not errors:
        for k, v in counts(feed).items():
            print(f"{k}: {v}")
        over = [s for s in feed["sessions"] if (s.get("context_percent") or 0) > 50]
        for s in sorted(over, key=lambda s: -s["context_percent"]):
            print(f"  over 50%: {s['name']} {s['context_percent']}%")
        print("PASS")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
