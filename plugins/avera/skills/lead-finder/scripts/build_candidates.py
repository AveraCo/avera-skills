#!/usr/bin/env python3
"""Merge DataForSEO business-listing results into one candidate list for a suburb + service run.

Usage:
  python3 build_candidates.py --lat -38.331 --lng 144.326 --radius 12 \
      --top3 "Elite Plumbing:73;MJ Pro Plumbing:114;Tomlinson Plumbing:109" \
      --out candidates.csv  RESULT_FILE [RESULT_FILE ...]

With --top3, the review ceiling is the highest top-3 count (anyone with fewer
reviews than the leader is still beatable) and the top-3 businesses themselves
are dropped. Rows with at least as many reviews as the #3 are flagged
"beats-a-top3" (good for email variant C). Without --top3, --max-reviews
(default 30) is the ceiling.

RESULT_FILE is a saved tool result from business_data_business_listings_search
(the persisted JSON file, or plain JSON of the API response). Optional extra
rows found in Google's local results view can be added with --extra extra.csv
(columns: name, phone, website, reviews, rating, suburb).

Output columns: name, category, suburb, postcode, distance_km, phone, website,
website_kind, reviews, rating, claimed, cid, source.
Rows are de-duplicated by phone, then by normalised name, filtered to the radius
and review ceiling, and sorted best-prospect first.
"""
import argparse
import csv
import json
import math
import re
import sys

SOCIAL_HOSTS = ("facebook.com", "instagram.com", "linktr.ee", "linkin.bio", "instabio")
TEMPLATE_HOSTS = ("wixsite.com", "godaddysites.com", "tradiesite.com.au", "business.site",
                  "squarespace.com", "weebly.com", "webnode", "site123")


def load_items(path):
    with open(path, encoding="utf-8") as fh:
        raw = json.load(fh)
    # Persisted tool results are a list of {type: text, text: "<json>"}.
    if isinstance(raw, list) and raw and isinstance(raw[0], dict) and "text" in raw[0]:
        raw = json.loads(raw[0]["text"])
    if isinstance(raw, dict) and "items" not in raw and "tasks" in raw:
        items = []
        for task in raw.get("tasks") or []:
            for res in task.get("result") or []:
                items.extend(res.get("items") or [])
        return items
    return (raw or {}).get("items") or []


def km(lat1, lng1, lat2, lng2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lng2 - lng1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def website_kind(url):
    u = (url or "").lower()
    if not u:
        return "none"
    if any(h in u for h in SOCIAL_HOSTS):
        return "social-only"
    if any(h in u for h in TEMPLATE_HOSTS):
        return "template-subdomain"
    return "own-domain"


def norm_name(name):
    return re.sub(r"[^a-z0-9]", "", (name or "").lower().replace("pty ltd", ""))


def norm_phone(phone):
    digits = re.sub(r"\D", "", phone or "")
    if digits.startswith("61"):
        digits = "0" + digits[2:]
    return digits


def score(row):
    # Lower is a better prospect: fewer reviews, no or weak website, unclaimed.
    s = row["reviews"]
    s -= {"none": 15, "social-only": 12, "template-subdomain": 8, "own-domain": 0}[row["website_kind"]]
    if row["claimed"] is False:
        s -= 5
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--lat", type=float, required=True)
    ap.add_argument("--lng", type=float, required=True)
    ap.add_argument("--radius", type=float, default=12.0)
    ap.add_argument("--max-reviews", type=int, default=30)
    ap.add_argument("--top3", help='"Name:count;Name:count;Name:count" from the Maps top 3')
    ap.add_argument("--extra", help="CSV of extra rows from Google local results")
    ap.add_argument("--out", default="candidates.csv")
    a = ap.parse_args()

    top3 = []
    if a.top3:
        for part in a.top3.split(";"):
            if ":" in part:
                name, count = part.rsplit(":", 1)
                top3.append((norm_name(name), int(count)))
    ceiling = max(c for _, c in top3) if top3 else a.max_reviews
    third = min(c for _, c in top3) if top3 else None

    rows = []
    for path in a.files:
        try:
            items = load_items(path)
        except Exception as exc:  # keep going if one file is bad
            print(f"skip {path}: {exc}", file=sys.stderr)
            continue
        for it in items:
            if it.get("type") not in (None, "business_listing"):
                continue
            addr = it.get("address_info") or {}
            rating = it.get("rating") or {}
            lat, lng = it.get("latitude"), it.get("longitude")
            dist = round(km(a.lat, a.lng, lat, lng), 1) if lat is not None and lng is not None else None
            url = it.get("url") or ""
            status = ((it.get("work_time") or {}).get("work_hours") or {}).get("current_status")
            if status == "closed_forever":
                continue
            rows.append({
                "name": it.get("title") or "",
                "category": it.get("category") or "",
                "suburb": addr.get("city") or "",
                "postcode": addr.get("zip") or "",
                "distance_km": dist,
                "phone": it.get("phone") or "",
                "website": url,
                "website_kind": website_kind(url),
                "reviews": rating.get("votes_count") or 0,
                "rating": rating.get("value"),
                "claimed": it.get("is_claimed"),
                "cid": it.get("cid") or "",
                "source": "dataforseo-listings",
            })

    if a.extra:
        with open(a.extra, encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                url = r.get("website") or ""
                rows.append({
                    "name": r.get("name", ""), "category": "", "suburb": r.get("suburb", ""),
                    "postcode": "", "distance_km": None, "phone": r.get("phone", ""),
                    "website": url, "website_kind": website_kind(url),
                    "reviews": int(r.get("reviews") or 0), "rating": r.get("rating") or None,
                    "claimed": None, "cid": "", "source": "google-local-results",
                })

    seen_phone, seen_name, out = set(), set(), []
    for r in rows:
        p, n = norm_phone(r["phone"]), norm_name(r["name"])
        if (p and p in seen_phone) or (n and n in seen_name):
            continue
        if p:
            seen_phone.add(p)
        if n:
            seen_name.add(n)
        if r["distance_km"] is not None and r["distance_km"] > a.radius:
            continue
        if r["reviews"] >= ceiling:
            continue
        if any(n and (n.startswith(t) or t.startswith(n)) for t, _ in top3):
            continue
        r["flag"] = "beats-a-top3" if third is not None and r["reviews"] >= third else ""
        out.append(r)

    out.sort(key=score)
    fields = ["name", "category", "suburb", "postcode", "distance_km", "phone", "website",
              "website_kind", "reviews", "rating", "claimed", "cid", "source", "flag"]
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(out)

    print(f"{len(rows)} listings read, review ceiling {ceiling}, {len(out)} candidates written to {a.out}")
    for r in out:
        print(f"- {r['name']} | {r['suburb']} {r['distance_km']}km | {r['reviews']} reviews | "
              f"{r['website_kind']} | {r['phone'] or 'no phone'} {r['flag']}")


if __name__ == "__main__":
    main()
