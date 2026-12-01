---
name: sulvo-revenue-audit
description: Audit a publisher's ad revenue readiness with Sulvo. Checks HTTPS certificates, crawler blocks, ads.txt and ad-manager setup, and runs agentic readiness audits. Use when the user asks about their Sulvo revenue, ad setup health, or onboarding status.
---

# Sulvo Revenue Audit

Tools backed by Sulvo (https://sulvo.com). All tools take a `domain` argument
unless noted otherwise.

## Tools

- `run_publisher_revenue_audit` — full revenue-readiness audit for a domain:
  certificate, crawler access, ads.txt and ad-manager configuration in one pass.
  Prefer this first; use the narrower tools below only for follow-up on a single
  failing check.
- `check_https_certificate` — TLS certificate validity and expiry for the domain.
- `check_crawler_blocks` — robots.txt and crawler user-agent access checks
  (Googlebot, Mediapartners-Google, ad crawlers).
- `run_agentic_readiness_audit` — agentic readiness audit: whether the site can
  be crawled, understood and transacted with by agentic ad buyers.

## Notes

- Results are read-only diagnostics; they never change the publisher's setup.
- If a check fails, report the failing check and its remediation hint verbatim.
- Onboarding flows (signup, activation workspaces) are exposed by the server as
  separate tools when the publisher's account is connected.