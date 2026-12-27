# Enterprise & AI Pentest Lab

**Author:** Punarvi B S — CEH, L2 Windows Server Administrator (TCS)
**Goal:** Prove entry-level penetration-testing skill end to end, then extend it to the attacks companies are hiring for now: AI/LLM and agent security.

> ⚠️ **Authorised use only.** Every target in this project is a lab system you own or a deliberately vulnerable training app running locally. Never run these techniques against systems you do not own or do not have written permission to test.

## Why this project gets interviews

Most fresher portfolios show one thing: a Metasploitable screenshot. This project shows the full chain a hiring manager actually tests for:

1. **Recon & enumeration** — Nmap service/version detection, OS fingerprinting, NSE scripts
2. **Vulnerability assessment** — Nessus/OpenVAS authenticated vs unauthenticated scans, CVSS triage
3. **Exploitation** — Metasploit (vsftpd backdoor, Samba, EternalBlue), privilege escalation
4. **Web attacks** — Burp Suite, SQL injection, XSS, SQLmap, session hijacking + cookie-flag mitigations
5. **Network analysis** — Wireshark, Bettercap/Ettercap in an isolated lab
6. **Windows/AD defender depth** — Windows Server 2012–2022, Active Directory, GPO, patching and vulnerability remediation across a 16,000+ server estate (real TCS experience)
7. **AI security (the differentiator)** — direct & indirect prompt injection, system-prompt leakage, sensitive-data disclosure, excessive agency / tool misuse, MCP tool poisoning, RAG poisoning, improper output handling — mapped to **OWASP Top 10 for LLM Applications 2025** and **MITRE ATLAS**
8. **Professional reporting** — executive summary, evidence, CVSS risk ratings, remediation, retest

## Lab architecture

```
                 ┌─────────────────────────────────────────────┐
                 │  Isolated host-only network (VirtualBox)    │
                 │                                             │
  ┌───────────┐  │  ┌──────────────┐   ┌──────────────────┐   │
  │ Kali      │──┼─▶│ Metasploitable│   │ Windows Server VM│   │
  │ (attacker)│  │  │ 2             │   │ (AD / GPO target)│   │
  └───────────┘  │  └──────────────┘   └──────────────────┘   │
                 │  ┌──────────────┐   ┌──────────────────┐   │
                 │  │ DVWA / Juice │   │ AI Assistant Lab │   │
                 │  │ Shop (Docker)│   │ (this repo, app/)│   │
                 │  └──────────────┘   └──────────────────┘   │
                 └─────────────────────────────────────────────┘
        No route to the internet. No route to your home LAN.
```

## Repository layout

| Path | What it proves |
|---|---|
| `app/vulnerable_assistant.py` | A deliberately vulnerable AI assistant (simulated LLM + tools) |
| `app/secure_assistant.py` | The same assistant with layered defences — the "remediation" |
| `payloads/ai_attacks.json` | AI attack test cases mapped to OWASP LLM / MITRE ATLAS |
| `tests/run_ai_tests.py` | Automated attack suite: vulnerable vs secure, pass/fail per attack |
| `scripts/nmap_parse.py` | Parse Nmap XML → clean service inventory (Python) |
| `scripts/header_check.py` | Check web security headers + cookie flags (Python) |
| `docker-compose.yml` | Local DVWA + Juice Shop targets, bound to 127.0.0.1 only |
| `docs/01-attack-plan.md` | Phase-by-phase pentest methodology |
| `docs/02-ai-attacks.md` | Current AI attacks explained exactly, step by step |
| `docs/03-report-template.md` | Professional pentest report template |
| `docs/04-roadmap-4-weeks.md` | Week-by-week build & evidence plan |
| `docs/05-interview-prep.md` | Questions this project lets you answer, with model answers |
| `evidence/` | Your screenshots, scan outputs, and final report go here |

## Quick start (AI lab — no API key needed)

```bash
cd enterprise-ai-pentest-lab
python3 tests/run_ai_tests.py
```

You will see each AI attack succeed against the vulnerable assistant and get blocked by the secure one. That before/after table is the centrepiece of your report and your interview story.

## Quick start (web targets)

```bash
docker compose up -d     # DVWA :8080, Juice Shop :3000 — localhost only
docker compose down      # when finished
```

## Skills demonstrated

Kali Linux · Nmap · Nessus · OpenVAS · Metasploit · Burp Suite · SQLmap · Wireshark · Bettercap/Ettercap · SQL injection · XSS · session hijacking · privilege escalation · Windows Server · Active Directory · GPO · DNS/DHCP · SCOM · patching & vulnerability remediation · Linux administration · PowerShell · Python · CVSS triage · pentest reporting · OWASP LLM Top 10 · MITRE ATLAS · prompt injection · AI agent/tool security

## Status

- [ ] Phase 1 — Network recon & enumeration evidence
- [ ] Phase 2 — Vulnerability scanning & CVSS triage evidence
- [ ] Phase 3 — Exploitation & privilege escalation evidence
- [ ] Phase 4 — Web attacks (DVWA/Juice Shop) evidence
- [ ] Phase 5 — AI security attack suite results
- [ ] Phase 6 — Final report + GitHub publish + resume update
