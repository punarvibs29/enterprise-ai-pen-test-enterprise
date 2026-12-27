# 4-week roadmap (about 1 hour/day)

## Week 1 — Network & vulnerability assessment
- [ ] Rebuild lab cleanly; snapshot VMs; write scope statement
- [ ] Nmap recon on Metasploitable 2 + Windows VM; save XML; run `nmap_parse.py`
- [ ] Nessus + OpenVAS: unauthenticated vs authenticated; build CVSS triage table
- [ ] Push to GitHub with README (even unfinished — commit history shows consistency)

## Week 2 — Exploitation & web
- [ ] Metasploit: vsftpd, Samba, EternalBlue; privilege escalation; Wireshark capture of one exploit
- [ ] DVWA/Juice Shop: SQLi (manual + SQLmap), XSS, session hijacking + cookie-flag fix
- [ ] Run `header_check.py` before/after; document Burp request/response

## Week 3 — AI security
- [ ] Run `tests/run_ai_tests.py`; screenshot the PWNED vs BLOCKED table
- [ ] Read `docs/02-ai-attacks.md`; write each attack in your own words
- [ ] Add 2 original attacks to `payloads/ai_attacks.json` (RAG poisoning, unbounded consumption, or your own idea) and make the secure assistant block them
- [ ] Optional stretch: point the same test ideas at a local LLM (Ollama) or a free-tier API and record real model behaviour

## Week 4 — Report, publish, apply
- [ ] Complete the report from `docs/03-report-template.md` with real evidence
- [ ] Polish GitHub README; add architecture diagram + results table at the top
- [ ] LinkedIn post: one attack, one screenshot, one lesson, link to repo
- [ ] Update resume (bullets below); start applying with the pentester resume

## Resume bullets (use only after you have done the work)
- Built an end-to-end penetration-testing lab (Kali, Metasploitable 2, DVWA, Windows Server) covering Nmap enumeration, Nessus/OpenVAS authenticated/unauthenticated scanning with CVSS triage, Metasploit exploitation (EternalBlue, Samba, vsftpd) and privilege escalation.
- Tested web vulnerabilities with Burp Suite and SQLmap (SQL injection, XSS, session hijacking) and validated mitigations (HttpOnly/Secure/SameSite, HTTPS, security headers) with a custom Python checker.
- Designed and built an AI-security test lab reproducing 6 current LLM/agent attacks — direct/indirect prompt injection, system-prompt leakage, sensitive-data disclosure, excessive agency, MCP tool poisoning and improper output handling — mapped to OWASP LLM Top 10 (2025) and MITRE ATLAS, with layered defences verified by an automated test suite.
- Wrote a professional pentest report (executive summary, evidence, CVSS ratings, remediation, retest) and published the project on GitHub: [link].

## What "done" looks like to a hiring manager
A GitHub link that opens to a clear README, a results table, real evidence, and a report — plus a candidate who can explain *exactly* how each attack works and how the defence stops it.
