# choose-gmb-post-time.py

Deterministic Australia/Melbourne posting-time picker for GMB posts.

The plugin directory accepts only Markdown, text, JSON, YAML and images, so this script is stored here as a fenced block. Write it to a working file before running it:

```bash
sed -n '/^````python$/,/^````$/{//!p}' ${CLAUDE_PLUGIN_ROOT}/skills/gmb-post/references/choose-gmb-post-time-script.md > choose-gmb-post-time.py
```

Edit the copy if a value needs changing; never edit this reference for a one-off run.

````python
"""Choose a deterministic Australia/Melbourne posting time for a GMB post."""
from __future__ import annotations

import argparse
import json
from datetime import date, datetime, time
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Australia/Melbourne")

SLOTS = {
    0: [time(10, 45), time(14, 15)],
    1: [time(10, 15), time(14, 15)],
    2: [time(10, 15), time(14, 15)],
    3: [time(10, 15), time(14, 15)],
    4: [time(9, 45), time(13, 30)],
    5: [time(9, 30), time(11, 15)],
    6: [time(16, 30)],
}

TYPE_OFFSET_MINUTES = {
    "update": 0,
    "offer": -15,
    "event": 15,
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", required=True, help="Target date as YYYY-MM-DD in Australia/Melbourne")
    parser.add_argument("--post-type", choices=["update", "offer", "event"], default="update")
    parser.add_argument("--now", help="Override current time as ISO datetime for tests/dry-runs")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    return parser.parse_args()


def with_offset(slot: time, minutes: int) -> time:
    base = datetime.combine(date(2000, 1, 1), slot)
    shifted = base.timestamp() + minutes * 60
    return datetime.fromtimestamp(shifted).time().replace(second=0, microsecond=0)


def choose(target: date, post_type: str, now: datetime) -> dict[str, str]:
    slots = [with_offset(slot, TYPE_OFFSET_MINUTES[post_type]) for slot in SLOTS[target.weekday()]]
    candidates = [datetime.combine(target, slot, TZ) for slot in slots]
    chosen = next((candidate for candidate in candidates if candidate > now), candidates[-1])
    passed = all(candidate <= now for candidate in candidates) if target == now.date() else False
    day_name = target.strftime("%A")
    rationale = f"{day_name} {post_type} slot using the Avera Co GMB timing heuristic."
    if passed:
        rationale += " Today's preferred slots have passed; use this only if posting today is required."
    return {
        "target_date": target.isoformat(),
        "timezone": "Australia/Melbourne",
        "recommended_time": chosen.isoformat(),
        "rationale": rationale,
    }


def main() -> int:
    args = parse_args()
    target = date.fromisoformat(args.date)
    now = datetime.fromisoformat(args.now).astimezone(TZ) if args.now else datetime.now(TZ)
    result = choose(target, args.post_type, now)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['recommended_time']} - {result['rationale']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
````
