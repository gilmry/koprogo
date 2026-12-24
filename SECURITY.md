# Security Policy

## Supported versions

| Branch | Status |
| --- | --- |
| `main` | New KoproGo, being designed. No application code and no release yet |
| `legacy` | Archived on 2026-12-24. **Do not deploy.** No security fix will be made |

The known findings on `legacy` are public in
[issue #1173](https://github.com/gilmry/koprogo/issues/1173). You do not need to report
them again.

## Reporting a Vulnerability

**Please do not open a public GitHub issue, pull request or discussion.**

1. **Preferred**: [report it privately on GitHub](https://github.com/gilmry/koprogo/security/advisories/new).
   Only the maintainer can read it, and the fix can be prepared there with you.
2. **Without a GitHub account**: write to **abuse@koprogo.com**. Send no personal
   data and no exploit in the first message; we will agree on a safe way.

Tell us what you can: the affected route, file or commit, the steps to reproduce,
and what an attacker would gain. An incomplete report is better than none.

### What you can expect

| Step | Delay |
| --- | --- |
| We acknowledge your report | 5 working days |
| Critical, or already exploited: fixed | 7 days |
| High: fixed | 30 days |
| Medium: fixed | 90 days |
| Low | decided at the next project review |

Fixing delays start when the report is confirmed. If we will miss one, we tell
you why and give a new date. Each confirmed report gets a severity, a due date
and a person in charge, in writing, and you are told all three.

One person maintains KoproGo. If nobody answers within 5 working days, write to
the other channel above, then to the
[Centre for Cybersecurity Belgium](https://ccb.belgium.be/cert/vulnerability-reporting-ccb),
the national coordinator. You do not have to wait for us to contact it: Belgian
law sets conditions for researchers, described on that page, and reporting to the
CCB is part of them.

### Disclosure

- Nothing is published before the fix: no detail in an issue, a commit message or
  a CI log. Until then the public repository carries at most a reference number.
- The details are published with the release notes after the fix, or 90 days after
  your report if we both agree. You are credited if you want to be.
- If personal data was exposed, the people concerned and the data protection
  authority are informed first, as the GDPR requires.

### Testing

There is nothing to test on `main` yet. Do not test any public demonstration
site, do not read or keep the data of others, and do not degrade a service.
