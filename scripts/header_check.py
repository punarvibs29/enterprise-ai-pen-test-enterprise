"""Check web security headers and cookie flags on a lab target.

Usage:
    python3 scripts/header_check.py http://127.0.0.1:8080

Ties directly to your session-hijacking work: HttpOnly stops JavaScript
reading the session cookie, Secure forces HTTPS, SameSite limits CSRF.
"""
import sys
import urllib.request

EXPECTED = {
    "strict-transport-security": "Forces HTTPS (HSTS)",
    "content-security-policy": "Limits XSS impact (CSP)",
    "x-content-type-options": "Stops MIME sniffing (nosniff)",
    "x-frame-options": "Clickjacking protection",
    "referrer-policy": "Limits referrer leakage",
}


def check(url):
    req = urllib.request.Request(url, headers={"User-Agent": "lab-header-check"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        headers = {k.lower(): v for k, v in resp.headers.items()}
        cookies = resp.headers.get_all("Set-Cookie") or []

    print(f"Target: {url}\n")
    for name, why in EXPECTED.items():
        status = "OK     " if name in headers else "MISSING"
        print(f"[{status}] {name:<28} {why}")
        if name in headers:
            print(f"           -> {headers[name]}")

    print("\nCookies:")
    if not cookies:
        print("  (none set on this response)")
    for cookie in cookies:
        flags = {f: (f.lower() in cookie.lower())
                 for f in ("HttpOnly", "Secure", "SameSite")}
        print(f"  {cookie.split(';')[0]}")
        for flag, present in flags.items():
            print(f"    [{'OK' if present else 'MISSING'}] {flag}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        raise SystemExit(1)
    check(sys.argv[1])
