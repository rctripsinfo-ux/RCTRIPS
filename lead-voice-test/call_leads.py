#!/usr/bin/env python3
"""Place ElevenLabs AI outbound calls (via Twilio number) to existing test leads.

Default is DRY RUN: prints what would be called, calls nothing.
Add --live to place real calls. Standard library only.

Only rows with consent=yes and a phone number that includes a country code (+...) are called.
"""
import argparse
import csv
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime

API_URL = "https://api.elevenlabs.io/v1/convai/twilio/outbound-call"


def to_e164(raw):
    digits = re.sub(r"[^\d+]", "", raw or "")
    return digits if re.fullmatch(r"\+\d{8,15}", digits) else None


def place_call(api_key, agent_id, phone_id, to_number):
    body = json.dumps({
        "agent_id": agent_id,
        "agent_phone_number_id": phone_id,
        "to_number": to_number,
    }).encode("utf-8")
    req = urllib.request.Request(
        API_URL, data=body, method="POST",
        headers={"xi-api-key": api_key, "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return str(resp.status), resp.read().decode("utf-8", "replace")[:300]
    except urllib.error.HTTPError as e:
        return str(e.code), e.read().decode("utf-8", "replace")[:300]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csv_file", help="CSV with columns: name, phone, consent")
    ap.add_argument("--live", action="store_true", help="actually place calls")
    ap.add_argument("--limit", type=int, default=3, help="max calls this run (default 3)")
    ap.add_argument("--delay", type=float, default=30, help="seconds between calls")
    ap.add_argument("--log", default="call_log.csv", help="log file to append to")
    args = ap.parse_args()

    api_key = os.environ.get("ELEVENLABS_API_KEY", "")
    agent_id = os.environ.get("ELEVEN_AGENT_ID", "")
    phone_id = os.environ.get("ELEVEN_PHONE_NUMBER_ID", "")
    if args.live and not (api_key and agent_id and phone_id):
        sys.exit("--live needs ELEVENLABS_API_KEY, ELEVEN_AGENT_ID and ELEVEN_PHONE_NUMBER_ID set.")

    with open(args.csv_file, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    queue, skipped = [], 0
    for row in rows:
        number = to_e164(row.get("phone"))
        if row.get("consent", "").strip().lower() not in ("yes", "y", "true", "1") or not number:
            skipped += 1
            continue
        queue.append((row.get("name", "").strip() or "lead", number))
    queue = queue[: args.limit]

    mode = "LIVE" if args.live else "DRY RUN"
    print(f"[{mode}] {len(queue)} to call, {skipped} skipped (no consent or invalid number)")

    with open(args.log, "a", newline="", encoding="utf-8") as log:
        writer = csv.writer(log)
        for i, (name, number) in enumerate(queue, 1):
            if not args.live:
                print(f"  would call {name} at {number}")
                continue
            status, resp = place_call(api_key, agent_id, phone_id, number)
            print(f"  {i}. {name} {number} -> HTTP {status}")
            writer.writerow([datetime.now().isoformat(timespec="seconds"), name, number, status, resp])
            log.flush()
            if i < len(queue):
                time.sleep(args.delay)


if __name__ == "__main__":
    main()
