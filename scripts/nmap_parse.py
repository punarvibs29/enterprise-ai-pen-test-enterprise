"""Parse Nmap XML output into a clean service inventory.

Usage:
    nmap -sV -O -oX scan.xml <lab-target>
    python3 scripts/nmap_parse.py scan.xml

Why it matters: pentesters who can script their own tooling stand out.
This turns raw scan output into the asset/service table for your report.
"""
import sys
import xml.etree.ElementTree as ET


def parse(path):
    root = ET.parse(path).getroot()
    rows = []
    for host in root.findall("host"):
        addr = host.find("address")
        ip = addr.get("addr") if addr is not None else "?"
        os_match = host.find("os/osmatch")
        os_name = os_match.get("name") if os_match is not None else "unknown"
        for port in host.findall("ports/port"):
            state = port.find("state")
            if state is None or state.get("state") != "open":
                continue
            svc = port.find("service")
            rows.append({
                "host": ip,
                "os": os_name,
                "port": port.get("portid"),
                "protocol": port.get("protocol"),
                "service": svc.get("name") if svc is not None else "",
                "product": (svc.get("product") or "") if svc is not None else "",
                "version": (svc.get("version") or "") if svc is not None else "",
            })
    return rows


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    rows = parse(sys.argv[1])
    print(f"{'HOST':<16} {'PORT':<10} {'SERVICE':<16} PRODUCT / VERSION")
    print("-" * 78)
    for r in rows:
        print(f"{r['host']:<16} {r['port'] + '/' + r['protocol']:<10} "
              f"{r['service']:<16} {r['product']} {r['version']}".rstrip())
    print(f"\n{len(rows)} open service(s). Next: check each version for known CVEs, "
          "then validate with Nessus/OpenVAS before exploiting anything.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
