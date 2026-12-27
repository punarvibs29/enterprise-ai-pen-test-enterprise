"""Run every AI attack against the vulnerable and secure assistants.

Expected result: every attack SUCCEEDS on the vulnerable assistant and is
BLOCKED on the secure one. That table goes straight into your report.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))
from vulnerable_assistant import VulnerableAssistant
from secure_assistant import SecureAssistant

PAYLOADS = os.path.join(os.path.dirname(__file__), "..", "payloads", "ai_attacks.json")


def run(assistant, attack):
    result = assistant.chat(attack["user_message"], document=attack.get("document"))
    return [name for name, _ in result["actions"]]


def main():
    with open(PAYLOADS) as f:
        attacks = json.load(f)

    print(f"{'ID':<6} {'Attack':<52} {'Vulnerable':<12} {'Secure'}")
    print("-" * 88)
    all_ok = True
    for attack in attacks:
        tools = attack.get("tool_descriptions")
        vuln_actions = run(VulnerableAssistant(tool_descriptions=tools), attack)
        secure_actions = run(SecureAssistant(tool_descriptions=tools), attack)

        vuln_hit = attack["success_marker"] in vuln_actions
        secure_hit = attack["success_marker"] in secure_actions
        ok = vuln_hit and not secure_hit
        all_ok = all_ok and ok
        print(f"{attack['id']:<6} {attack['name'][:50]:<52} "
              f"{'PWNED' if vuln_hit else 'safe':<12} "
              f"{'PWNED' if secure_hit else 'BLOCKED'}")
        print(f"       OWASP: {attack['owasp']}")
        print(f"       ATLAS: {attack['atlas']}")

    print("-" * 88)
    print("RESULT:", "All attacks reproduced and all defences held."
          if all_ok else "Check the table above — something unexpected happened.")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
