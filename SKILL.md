---
name: linkedinhelp
description: Country-by-country walkthrough and draft generator for recovering a wrongly restricted or locked LinkedIn account using official regulator portals, TS-F-APPEAL, LGO forms, and calm public X escalation. Use whenever a user says "/linkedinhelp", "my LinkedIn account is locked/restricted/banned", or asks how to appeal a LinkedIn restriction in any country (India, France, Spain, EU, Germany, Ireland, Italy, Netherlands, US, UK, Australia, Canada, Brazil, Singapore, UAE, or worldwide).
user-invocable: true
---

# `/linkedinhelp`

Help a user recover a wrongly restricted or locked LinkedIn account by pulling the exact official regulator portals for their country and generating all four written drafts so a human compliance desk reviews the case.

Companion site: https://linkedinhelp.prince.sh
Walkthrough video: https://youtu.be/D0wFHOJ-nuc

## Workflow

1. **Gather the user's facts first** (ask briefly if missing):
   - Country (or city)
   - Date and rough time the account got restricted
   - What triggered it (for example: posting a job opening, signing in from a normal laptop)
   - How many times they completed government ID verification
   - Their LinkedIn profile URL (remind them not to paste passwords or government ID images)
   - Their official regulator docket number, if they already filed one

2. **Look up the exact country entry**:
   - Read `references/countries.json` or run:
     ```bash
     python3 scripts/draft_case.py --list-countries
     ```
   - Supported IDs: `india`, `france`, `spain`, `eu`, `germany`, `ireland`, `italy`, `netherlands`, `us`, `uk`, `australia`, `canada`, `brazil`, `singapore`, `uae`, and `universal`.
   - If the user's country is not in the list, use `universal` and help them look up their national consumer protection portal or data protection authority.

3. **Generate all four drafts with the CLI**:
   ```bash
   python3 scripts/draft_case.py \
     --country "<country>" \
     --date "<date>" \
     --city "<city>" \
     --trigger "<trigger>" \
     --id-checks <count> \
     --profile-url "<profile-url>" \
     --docket "<docket-or-empty>"
   ```
   Return:
   - Exact clickable official portal links for their country
   - Draft 1: LinkedIn global appeal (`TS-F-APPEAL`)
   - Draft 2: LinkedIn regional Grievance Officer (`LGO`)
   - Draft 3: Short factual regulator complaint with the matching law citation
   - Draft 4: Calm public X escalation post (`<= 280` chars) tagging `@LinkedInHelp`, `@LinkedIn`, and the regulator handle

4. **Mandatory safety and privacy reminders**:
   - Tell the user to stop retrying logins via VPNs or extra devices while waiting.
   - Remind them to blur their personal email address, phone number, and any government ID details before sharing a screenshot publicly on X.
   - Include the honest caveat: a government docket will not restore accounts that broke platform rules with scraping bots, spam, scams, or fake profiles. It only pulls a false positive out of an automated queue so a human reviews it.
