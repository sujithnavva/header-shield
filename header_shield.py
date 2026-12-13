"""Check HTTP security headers for a URL. Stdlib only."""
import argparse, json, sys, urllib.error, urllib.parse, urllib.request

CHECKS = {
    "strict-transport-security": ("HSTS", "Forces HTTPS and prevents downgrade attacks."),
    "content-security-policy": ("CSP", "Limits where scripts and resources can load from."),
    "x-content-type-options": ("X-Content-Type-Options", "Stops MIME-type sniffing."),
    "x-frame-options": ("X-Frame-Options", "Helps prevent clickjacking."),
    "referrer-policy": ("Referrer-Policy", "Controls how much referrer data leaks."),
    "permissions-policy": ("Permissions-Policy", "Restricts powerful browser features."),
}

def evaluate(headers):
    lower = {k.lower(): v for k, v in headers.items()}
    results = []
    for key, (name, why) in CHECKS.items():
        present = key in lower
        results.append({"header": name, "present": present,
                        "value": lower.get(key), "why_it_matters": why})
    score = round(100 * sum(r["present"] for r in results) / len(results))
    return {"score": score, "grade": "A" if score >= 90 else "B" if score >= 70 else "C" if score >= 50 else "F",
            "results": results}

def fetch(url):
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError(f"unsupported URL (use http/https with a host): {url!r}")
    req = urllib.request.Request(url, headers={"User-Agent": "header-shield/1.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return dict(resp.headers.items())

def main(argv=None):
    p = argparse.ArgumentParser(description="Score a site's HTTP security headers")
    p.add_argument("url"); p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    try:
        report = evaluate(fetch(a.url))
    except (ValueError, urllib.error.URLError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr); return 2
    report["url"] = a.url
    if a.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"{a.url}\nScore: {report['score']}/100  Grade: {report['grade']}\n")
        for r in report["results"]:
            print(f"[{'PASS' if r['present'] else 'MISS'}] {r['header']} - {r['why_it_matters']}")
    return 0 if report["score"] >= 50 else 1

if __name__ == "__main__":
    sys.exit(main())
