# Security Policy

## Supported Versions

| Version | Supported |
| ------- | --------- |
| 0.1.x   | ✅ Yes     |
| < 0.1   | ❌ No      |

This is an educational course repository; only the latest tagged release on
`main` receives fixes.

## Reporting a Vulnerability

**Please do not open a public issue for security vulnerabilities.**

Instead, email **security@yourdomain.com** with:

- A description of the vulnerability and its potential impact
- Steps to reproduce (proof-of-concept code, if available)
- Any suggested remediation

You should receive an acknowledgment within **48 hours**.

## Disclosure Timeline

| Stage | Target Timeline |
|-------|------------------|
| Acknowledge report | Within 48 hours |
| Initial assessment | Within 5 business days |
| Fix developed & verified | Typically within 30 days |
| Public disclosure | Within 90 days, or sooner by mutual agreement |

We follow a coordinated / responsible disclosure model: we ask reporters to
give us reasonable time to ship a fix before any public disclosure, and we
credit reporters (unless they prefer to stay anonymous) once a fix ships.

## Security Best Practices for Users of This Repo

- **Never commit `.env`** — it's already in `.gitignore`; only commit
  `.env.example` with placeholder values.
- Rotate API keys immediately if you suspect they've leaked (e.g. pushed to a
  public repo, pasted into a shared notebook output).
- Use separate API keys for development and production, with spending limits
  configured on the provider's dashboard where possible.
- When deploying `app/main.py`, put it behind authentication before exposing
  it publicly — see [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md).
- Review third-party tool/agent code before running it — agents that call
  tools can take actions on your behalf, so treat new tools like you would
  any other third-party code.
- Don't point the `calculator` tool pattern in `examples/agent_demo.py` at
  Python's `eval()`/`exec()` if you extend it — the included implementation
  deliberately uses a restricted `ast`-based evaluator instead.

## Responsible Disclosure

We ask security researchers to:

- Give us reasonable time to investigate and fix an issue before public
  disclosure.
- Make a good-faith effort to avoid privacy violations, data destruction,
  and service interruption during research.
- Only interact with test accounts and data you own.

Thank you for helping keep this project and its users safe.
