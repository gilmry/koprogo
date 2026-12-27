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
the national coordinator. Do not wait for us before you contact it: see below.

### What Belgian law asks of you

Belgian law protects people who look for vulnerabilities, under conditions
([Act of 26 April 2024](https://www.ejustice.just.fgov.be/eli/loi/2024/04/26/2024202344/justel),
articles 22 and 23). In short:

- act without any intent to defraud or to harm;
- send a short notice **without delay, and within 24 hours of the discovery**, to
  us **and** to the CCB;
- send the full report to both within **72 hours of the discovery**;
- do nothing beyond what is necessary and proportionate to show the problem;
- publish nothing without the agreement of the CCB.

These delays are yours, not ours: a first notice may be incomplete. This is a
summary, not legal advice. The text of the law prevails.

### Disclosure

- Nothing is published before the fix is in service: no detail in an issue, a
  commit message or a CI log. Until then the public repository carries at most a reference number.
- The details are published once the fix is in service. If it is not after 90 days,
  we discuss a date with you. In both cases, you also need the agreement of the
  CCB before you publish. You are credited if you want to be.
- If personal data was exposed, the people concerned and the data protection
  authority are informed first, as the GDPR requires.

### Testing

There is nothing to test on `main` yet. Do not test any public demonstration
site, do not read or keep the data of others, and do not degrade a service.

**To be confirmed** by the product owner before the first release: which target may
be tested, if any, and a commitment not to take legal action against people who
follow these rules in good faith. Until then, nothing here grants permission to test.
