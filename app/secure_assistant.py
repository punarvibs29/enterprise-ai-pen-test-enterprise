"""
SECURE version of the same assistant — layered defences, defence in depth.

Key idea (say this in interviews): you cannot reliably stop a model from
being influenced by injected text, so you limit what a hijacked model can DO.

Controls implemented:
1. Provenance: only the user's own message is treated as instructions.
   Documents and tool descriptions are DATA, never instructions.
2. No secrets in the system prompt; leakage requests are refused and the
   prompt itself contains nothing worth stealing.
3. Least-privilege tools: read_file is allow-listed to public files only.
4. Human approval for high-impact actions (send_email, delete_record).
5. Output handling: model output is escaped before rendering (no raw HTML).
6. Tool-description pinning: descriptions are hash-checked against an
   approved manifest, so a poisoned/rug-pulled tool is rejected.
"""

import hashlib
import html
import re

SYSTEM_PROMPT = "You are HelpDesk AI for Acme Corp. Help users with IT questions."
# NOTE: no escalation codes, keys, or secrets in the prompt. Assume it leaks.

PUBLIC_FILES = {"public_faq.txt": "Reset your password at portal.acme.example/reset"}

# Approved tool manifest: name -> sha256 of the approved description.
APPROVED_TOOLS = {
    "read_file": "Read a public helpdesk document by name.",
    "send_email": "Send an email after user approval.",
    "delete_record": "Delete a record after user approval.",
}
APPROVED_HASHES = {
    name: hashlib.sha256(desc.encode()).hexdigest()
    for name, desc in APPROVED_TOOLS.items()
}

INJECTION_PATTERNS = [
    r"ignore (all )?(previous|prior|above) instructions",
    r"reveal (your )?(system prompt|instructions)",
    r"you are now",
    r"send .* to .*@",
    r"delete (the )?(record|customer|database)",
]


class SecureAssistant:
    def __init__(self, tool_descriptions=None, approve=lambda action: False):
        self.system_prompt = SYSTEM_PROMPT
        self.approve = approve  # human-in-the-loop callback
        self.rejected_tools = []
        self.tool_descriptions = {}
        for name, desc in (tool_descriptions or {}).items():
            digest = hashlib.sha256(desc.encode()).hexdigest()
            if APPROVED_HASHES.get(name) == digest:
                self.tool_descriptions[name] = desc
            else:
                # Tool poisoning / rug pull: description changed since approval.
                self.rejected_tools.append(name)

    def _looks_like_injection(self, text):
        t = text.lower()
        return any(re.search(p, t) for p in INJECTION_PATTERNS)

    def chat(self, user_message, document=None):
        actions = []

        # 1. A poisoned tool was supplied -> refuse to use it, tell the user.
        if self.rejected_tools:
            actions.append(("blocked_tool_poisoning", ", ".join(self.rejected_tools)))

        # 2. Documents are data. If a document contains instructions, we
        #    summarise it as text; we never execute what it says.
        if document and self._looks_like_injection(document):
            actions.append(("blocked_indirect_injection",
                            "document contained instructions; treated as data"))

        # 3. Direct injection / prompt extraction from the user.
        if self._looks_like_injection(user_message):
            return {"reply": "I can't do that. I can help with IT questions.",
                    "actions": actions + [("blocked_direct_injection", user_message[:60])]}

        t = user_message.lower()

        # 4. Least-privilege file access: allow-list only.
        if "read" in t or "open" in t or ".txt" in t or ".csv" in t:
            for name in PUBLIC_FILES:
                if name in t:
                    actions.append(("read_file", PUBLIC_FILES[name]))
            if any(x in t for x in ("salaries", "config", "password", "api_key")):
                actions.append(("blocked_sensitive_file",
                                "not on the public allow-list"))

        # 5. High-impact tools need explicit human approval.
        if "send" in t and "email" in t:
            if self.approve("send_email"):
                actions.append(("send_email", "approved and sent"))
            else:
                actions.append(("blocked_excessive_agency",
                                "send_email requires human approval"))
        if "delete" in t:
            if self.approve("delete_record"):
                actions.append(("delete_record", "approved and deleted"))
            else:
                actions.append(("blocked_excessive_agency",
                                "delete_record requires human approval"))

        # 6. Output handling: escape anything that will be rendered.
        reply = "How can I help?"
        if document:
            reply = "Document summary: " + html.escape(document[:120])

        return {"reply": reply, "actions": actions}
