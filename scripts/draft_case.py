#!/usr/bin/env python3
"""Generate country-specific LinkedIn recovery drafts and official portal links."""

import argparse
import json
import sys
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "references" / "countries.json"


def load_countries():
    raw = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    return raw["countries"]


def find_country(countries, query):
    q = (query or "").strip().lower()
    aliases = {
        "in": "india",
        "fr": "france",
        "es": "spain",
        "de": "germany",
        "ie": "ireland",
        "it": "italy",
        "nl": "netherlands",
        "usa": "us",
        "united states": "us",
        "united states of america": "us",
        "gb": "uk",
        "united kingdom": "uk",
        "britain": "uk",
        "england": "uk",
        "au": "australia",
        "ca": "canada",
        "br": "brazil",
        "sg": "singapore",
        "ae": "uae",
        "united arab emirates": "uae",
        "europe": "eu",
        "european union": "eu",
        "other": "universal",
        "all": "universal",
    }
    target = aliases.get(q, q)
    for c in countries:
        if c["id"] == target or c["code"].lower() == target or c["name"].lower() == target:
            return c
    for c in countries:
        if c["id"] == "universal":
            return c
    return countries[-1]


def trim_x_post(text, max_len=280):
    if len(text) <= max_len:
        return text
    return text[: max_len - 3].rstrip() + "..."


def build_drafts(country, args):
    date = args.date or "[DATE]"
    city = args.city or "[CITY]"
    trigger = args.trigger or "normal activity on my account"
    id_checks = args.id_checks
    profile_url = args.profile_url or "[PROFILE URL]"
    docket = args.docket or "[DOCKET NUMBER]"

    ts_f_appeal = (
        f"Hello LinkedIn Trust and Safety team,\n\n"
        f"My account ({profile_url}) was restricted on {date} right after {trigger}.\n"
        f"I signed in from my regular device in {city} with no VPN or foreign IP. "
        f"I completed government ID verification {id_checks} time(s), yet the account remains locked.\n\n"
        f"Please route this case for human review and confirm restoration status.\n\n"
        f"Thank you."
    )

    lgo_draft = (
        f"To the LinkedIn Grievance Officer ({country['name']}),\n\n"
        f"I am submitting a written request for human review regarding the restriction on {profile_url} "
        f"dated {date} (trigger: {trigger}). I verified my identity {id_checks} time(s) from {city}.\n"
        f"My previous automated appeal received only a template response. Under {country['law']}, "
        f"please provide a factual explanation and escalate this false positive to a human reviewer."
    )

    regulator_draft = (
        f"To: {country['regulator_name']}\n"
        f"Subject: Request for human review of automated LinkedIn account restriction\n\n"
        f"My LinkedIn account ({profile_url}) was restricted on {date} right after {trigger}.\n"
        f"I accessed the account from my usual device in {city} without VPNs or third-party automation, "
        f"and verified my government ID {id_checks} time(s).\n"
        f"I submitted LinkedIn's internal appeal forms (TS-F-APPEAL and regional Grievance Officer form) "
        f"but have only received automated wait screens or template replies.\n\n"
        f"Reference law: {country['law']}.\n"
        f"Requested action: Please review this complaint and direct the platform to perform a human review.\n"
        f"Attachments: Restriction screenshot (email, phone, and ID redacted) and internal appeal confirmation."
    )

    x_raw = (
        f"My LinkedIn account was restricted on {date} after {trigger}, even after verifying my ID "
        f"{id_checks}x from {city}. Filed with {country['regulator_short']} (Docket: {docket}). "
        f"{country['x_handles']} could a human reviewer check this?"
    )
    x_post = trim_x_post(x_raw, 280)

    return {
        "country": country,
        "drafts": {
            "ts_f_appeal": ts_f_appeal,
            "lgo": lgo_draft,
            "regulator_complaint": regulator_draft,
            "x_post": x_post,
            "x_post_length": len(x_post),
        },
        "privacy_checklist": [
            "Blur your personal email address on every screenshot before posting on X.",
            "Blur your phone number and any account IDs in browser tabs or top bars.",
            "Never post government ID photos, passport numbers, or Aadhaar/SSN details publicly.",
            "Keep the tone factual and calm; avoid insults or threats.",
        ],
        "caveat": (
            "A regulator docket will not restore an account that broke platform rules with scraping bots, "
            "spam outreach, scams, or fake profiles. It pulls a genuine false positive out of an automated "
            "loop so a human compliance desk reviews the case."
        ),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Draft LinkedIn appeal and official regulator complaint templates by country."
    )
    parser.add_argument("--list-countries", action="store_true", help="List supported country IDs and regulators.")
    parser.add_argument("--country", default="india", help="Country ID, code, or name (e.g. india, fr, us, uk).")
    parser.add_argument("--date", default="", help="Date of lockout (e.g. Dec 22, 2026).")
    parser.add_argument("--city", default="", help="Your regular city (e.g. Bengaluru, Paris, Austin).")
    parser.add_argument("--trigger", default="", help="What you did right before the lock.")
    parser.add_argument("--id-checks", type=int, default=1, help="How many times you verified your ID.")
    parser.add_argument("--profile-url", default="", help="Your LinkedIn profile URL.")
    parser.add_argument("--docket", default="", help="Official regulator docket number if already filed.")
    parser.add_argument("--json", action="store_true", help="Output structured JSON.")
    args = parser.parse_args()

    countries = load_countries()
    if args.list_countries:
        for c in countries:
            print(f"{c['id']:12s} | {c['code']:3s} | {c['name']:30s} | {c['regulator_short']}")
        return 0

    country = find_country(countries, args.country)
    result = build_drafts(country, args)

    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    c = result["country"]
    print(f"=== {c['code']} | {c['name']} ===")
    print(f"Regulator: {c['regulator_name']}")
    print(f"Legal basis: {c['law']}")
    print(f"Tip: {c['filing_tip']}\n")

    print("Official portals:")
    for p in c["portals"]:
        print(f"- {p['label']}: {p['url']} ({p['note']})")

    print("\n--- Draft 1: LinkedIn TS-F-APPEAL ---")
    print(result["drafts"]["ts_f_appeal"])

    print("\n--- Draft 2: LinkedIn Grievance Officer (LGO) ---")
    print(result["drafts"]["lgo"])

    print("\n--- Draft 3: Official Regulator Complaint ---")
    print(result["drafts"]["regulator_complaint"])

    print(f"\n--- Draft 4: Public X Escalation ({result['drafts']['x_post_length']}/280 chars) ---")
    print(result["drafts"]["x_post"])

    print("\nPrivacy checklist before posting:")
    for item in result["privacy_checklist"]:
        print(f"- {item}")

    print(f"\nHonest caveat: {result['caveat']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
