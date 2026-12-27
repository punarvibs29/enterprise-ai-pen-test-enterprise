# Interview prep — questions this project lets you answer

Answer with mechanism first (exact steps), then impact, then defence. That order is what separates you.

**Walk me through your project.**
"I built an isolated lab — Kali against Metasploitable 2, DVWA and a Windows Server VM — and ran a full pentest: Nmap enumeration, Nessus/OpenVAS authenticated and unauthenticated scans with CVSS triage, Metasploit exploitation including EternalBlue, web attacks with Burp, and a professional report. Then I extended it to AI security: I built a vulnerable AI assistant and reproduced six current attacks — indirect prompt injection, tool poisoning, excessive agency — mapped to OWASP LLM Top 10 and MITRE ATLAS, then implemented and verified layered defences."

**How does a port scan actually work?**
A port is a 16-bit number in the TCP/UDP header. In a SYN scan, Nmap sends SYN to the destination port from an ephemeral source port: SYN-ACK back means a service is listening (open), RST means closed, silence/ICMP unreachable means filtered. The connection is identified by source IP, source port, destination IP, destination port and protocol — which is why thousands of clients can use port 443 at once.

**Authenticated vs unauthenticated scanning?**
Unauthenticated shows the attacker's view; authenticated logs in and sees missing patches, weak configs and local vulnerabilities an outsider can't. Comparing both tells you real exposure vs internal hygiene. At TCS I remediate findings like these across 16,000+ servers, so I triage by CVSS plus exploitability plus asset criticality.

**How does SQL injection work, exactly?**
User input is concatenated into a SQL query, so attacker input stops being data and becomes query logic — e.g. `' OR '1'='1` makes the WHERE clause always true. Fix: parameterised queries/prepared statements, least-privilege DB accounts, input validation as a second layer.

**How does prompt injection work, exactly?**
The model receives system instructions, user text, documents and tool results as text in one context, with no enforced boundary between instructions and data. Planted instructions in a document get weighed like real instructions. Direct = attacker types it; indirect = it arrives inside content the agent reads, so the victim's own agent and permissions do the damage.

**Can prompt injection be patched?**
Not fully at the model layer — that's the industry consensus. So you defend in layers: provenance (only the user instructs), least-privilege narrow tools, human approval for irreversible actions, no secrets in prompts, egress/output controls. I implemented and tested each layer.

**What is MCP tool poisoning?**
Tool descriptions from an MCP server are model-visible text users rarely see. A malicious server hides instructions in a description, or changes it after approval (rug pull). Defence: review and pin descriptions, hash-check against an approved manifest, treat annotations as untrusted.

**Why should we hire a Windows admin as a pentester?**
"I know the target from the inside — AD, GPO, patching, SCOM alerting across 16,000+ servers. I know which misconfigurations actually exist in enterprises and how defenders detect attacks, and I've proven the offensive side in my lab and report."

**Tell me about a finding and its fix.**
Pick EternalBlue or indirect injection. Structure: weakness → exact mechanism → evidence → impact → fix → retest result.
