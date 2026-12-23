# `/linkedinhelp`

An AI agent skill and zero-dependency Python CLI that writes all four drafts and pulls the right official government regulator portals to recover a wrongly restricted or locked LinkedIn account in 16 regions worldwide.

- Live website: https://linkedinhelp.prince.sh
- 3:43 walkthrough video: https://youtu.be/D0wFHOJ-nuc

## Why I built this

On December 22, 2026, LinkedIn locked my account for the third time right after I listed a Managing Director job opening from my normal laptop in Bengaluru. I verified my government ID three times and kept hitting a generic 48-hour wait screen.

Standard support tickets stay stuck in automated queues. Once I filed formal complaints in India (National Consumer Helpline Docket `11032505` and Grievance Appellate Committee Appeal `319726/2026` under IT Rules 2021) and posted the docket calmly on X, my account came back 18 hours later. Minutes after I posted that update, someone in France replied asking how to recover their banned account too, so I turned the method into this skill and website.

## Install

### One line (Claude Code, Codex, Cursor, Windsurf, Antigravity, OpenClaw)

```bash
npx skills add princejain756/linkedinhelp
```

### Manual clone

```bash
git clone https://github.com/princejain756/linkedinhelp ~/.agents/skills/linkedinhelp
```

For Antigravity / Gemini config:

```bash
ln -s ~/.agents/skills/linkedinhelp ~/.gemini/config/skills/linkedinhelp
```

## Prompt to give your agent

Paste this into Claude Code, Codex, Cursor, or Antigravity after installing:

```text
Use /linkedinhelp. My LinkedIn account was restricted in [COUNTRY] on [DATE] right after [WHAT HAPPENED]. I verified my ID [NUMBER] times from [CITY]. Pull the official portals for my country and draft my TS-F-APPEAL, Grievance Officer email, regulator complaint, and calm X post.
```

## Direct CLI usage (no agent needed)

```bash
# List all 16 supported regions
python3 scripts/draft_case.py --list-countries

# Generate all 4 drafts for France
python3 scripts/draft_case.py \
  --country france \
  --date "Dec 23, 2026" \
  --city "Paris" \
  --trigger "updating my job profile" \
  --id-checks 2 \
  --profile-url "https://www.linkedin.com/in/your-handle" \
  --docket "ARCOM-12345"
```

Pass `--json` for structured output. The X escalation draft is automatically kept within 280 characters.

## Supported regions (16)

| Code | Region | Regulator(s) | Legal basis |
| :--- | :--- | :--- | :--- |
| `IN` | India | NCH + GAC | IT Rules 2021, Rule 3(2) & 4(8) |
| `FR` | France | ARCOM + CNIL | EU DSA & GDPR Art. 22 |
| `ES` | Spain | CNMC + AEPD | EU DSA & GDPR |
| `EU` | EU (27 Countries) | National Digital Services Coordinators | EU DSA Art. 20 & 21 |
| `DE` | Germany | Bundesnetzagentur + BfDI | EU DSA, DDG & GDPR |
| `IE` | Ireland | Coimisiun na Mean + DPC | EU DSA & GDPR (LinkedIn EU HQ) |
| `IT` | Italy | AGCOM + Garante Privacy | EU DSA & GDPR |
| `NL` | Netherlands | ACM + Autoriteit Persoonsgegevens | EU DSA & GDPR |
| `US` | United States | FTC + State AG + California AG | Federal & State Consumer Law |
| `UK` | United Kingdom | ICO | UK GDPR |
| `AU` | Australia | eSafety + OAIC | Privacy Act 1988 |
| `CA` | Canada | OPC + Competition Bureau | PIPEDA |
| `BR` | Brazil | ANPD + Consumidor.gov.br | LGPD |
| `SG` | Singapore | PDPC | PDPA |
| `AE` | United Arab Emirates | TDRA | UAE PDPL |
| `ALL` | Any other country | National consumer or data authority | Universal search formula |

## Privacy before posting publicly

- Blur your email address, phone number, and any browser tab account IDs before posting a screenshot on X.
- Never post passport, national ID, or driver's license photos publicly.
- Stop retrying logins over VPNs or extra devices while your appeal is open.

## Honest caveat

A regulator docket will not restore an account that broke platform rules with scraping bots, spam, scams, or fake profiles. It only pulls a false positive out of an automated loop so a human compliance desk reads your case.

## Author

Built by Prince Jain (Senior AI & Full-Stack Software Engineer).
- YouTube: https://www.youtube.com/@princejain756
- X: https://x.com/princejain756
- Not affiliated with LinkedIn.
