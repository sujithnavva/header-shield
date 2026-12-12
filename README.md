# 🛡️ header-shield

**How well does your site defend itself in the browser? Find out in one command.**

`header-shield` checks the HTTP security headers that stop clickjacking,
MIME sniffing, protocol downgrades and data leakage — then scores the site
and explains, in plain English, why each missing header matters.

## Quick start

```bash
python header_shield.py https://example.com
python header_shield.py https://example.com --json
```

```text
https://example.com
Score: 83/100  Grade: B

[PASS] HSTS - Forces HTTPS and prevents downgrade attacks.
[MISS] CSP - Limits where scripts and resources can load from.
```

## Why it exists

Security headers are free defence. Most sites still ship without them.
This tool makes the gap visible in seconds — no dependencies, Python stdlib only.

## Tests

```bash
python -m unittest discover -s tests -v
```

Built by [Sujith Kumar Navva](https://github.com/sujithnavva) — Cybersecurity Engineer | Securing systems at scale.
