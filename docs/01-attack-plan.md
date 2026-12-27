# Attack plan — phase by phase

For every phase: do it, screenshot it, save output in `evidence/`, write 3 lines — what you did, what you found, why it matters. That habit is what turns a lab into a portfolio.

## Phase 0 — Lab safety (say this first in interviews)
- VirtualBox **host-only** network. Kali + targets only. No internet, no home LAN.
- Snapshot every VM before exploitation so you can reset.
- Scope statement: "I only test systems I own, in an isolated lab."

## Phase 1 — Recon & enumeration (Nmap)
```bash
nmap -sn 192.168.56.0/24                 # host discovery
nmap -sV -sC -O -oX evidence/nmap.xml <target>
python3 scripts/nmap_parse.py evidence/nmap.xml
```
Know exactly: TCP SYN scan sends SYN → SYN-ACK = open, RST = closed, no reply/ICMP unreachable = filtered. Source port is ephemeral; destination port identifies the service; the 4-tuple (src IP, src port, dst IP, dst port) identifies the connection. `-sV` probes the service banner/protocol; NSE scripts (`-sC`) run default checks per service.

**Evidence:** scan output + parsed service inventory + 1 paragraph interpreting the attack surface.

## Phase 2 — Vulnerability assessment (Nessus + OpenVAS)
- Run **unauthenticated** scan (attacker's view), then **authenticated** scan (defender's view).
- Compare: what does authentication reveal that an outsider cannot see?
- Triage by **CVSS** + exploitability + asset criticality — not CVSS alone.
- This is where your TCS patching experience becomes a story: "I remediate these findings at 16,000-server scale; here I find and prioritise them."

**Evidence:** both scan reports, a triage table (finding, CVSS, exploitable?, fix, priority).

## Phase 3 — Exploitation & privilege escalation (Metasploit)
- vsftpd backdoor (Metasploitable 2), Samba, EternalBlue (MS17-010) on the Windows VM.
- For each: vulnerability → exploit module → session → `getuid`/`whoami` → privilege escalation path → what an attacker does next.
- Capture traffic in **Wireshark** during one exploit and annotate the packets.

**Evidence:** session screenshots, Wireshark capture notes, privilege-escalation steps.

## Phase 4 — Web attacks (DVWA + Juice Shop, Burp Suite)
- SQL injection (manual first, then SQLmap) — explain exactly: user input concatenated into a query changes the query's logic.
- XSS (reflected + stored) — payload executes in the victim's browser, in the site's origin.
- Session hijacking with Burp/Bettercap in the lab; then prove the fix:
  `python3 scripts/header_check.py http://127.0.0.1:8080` — HttpOnly, Secure, SameSite, HTTPS.
- Intercept and modify one request in Burp Repeater; document request/response.

**Evidence:** Burp screenshots, payloads, header-check output before/after.

## Phase 5 — AI security (the differentiator)
```bash
python3 tests/run_ai_tests.py
```
Then go deeper using `docs/02-ai-attacks.md`: for each of the 6 attacks write the exact mechanism, the OWASP LLM / MITRE ATLAS mapping, the impact, and the layered defence. Add 2 attacks of your own to `payloads/ai_attacks.json` (e.g. RAG poisoning, unbounded consumption) — original test cases impress interviewers more than copied ones.

## Phase 6 — Report & publish
- Fill in `docs/03-report-template.md` with your real evidence.
- Publish to GitHub (README first — recruiters read that, not code).
- Add the resume bullets from `docs/04-roadmap-4-weeks.md`.
- Post a short LinkedIn write-up: one attack, one screenshot, one lesson.
