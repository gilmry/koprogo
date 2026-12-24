# Security Policy

## Supported Versions

No version has been released yet: there is no tag and no production system. Only
the head of `feature/dev` receives security fixes. This section will list the
first release, with a link to it, on the day it is tagged.

## Known Security Advisories

The following security advisories are known and have been assessed for risk:

Each accepted risk below matches one entry of `backend/.cargo/audit.toml`. The
guard `backend/tests/garde_risques_acceptes.rs` fails when an entry no longer
matches `Cargo.lock` (package, exact version, or the crates that pull it in),
has no written reason, or reaches its review date.

### RUSTSEC-2023-0071: rsa 0.9.10 - Marvin Attack

**Status**: Accepted Risk (Not Compiled)
**Severity**: 5.9 (Medium)
**Affected**: `rsa 0.9.10` via `sqlx-mysql`
**Last-Reviewed**: 2026-12-23 · **Next review**: 2027-03-23

- `sqlx-mysql` appears in `Cargo.lock` but is never compiled: only the `postgres` feature of `sqlx` is enabled (`cargo tree -i rsa --target all -e all` prints nothing)
- No fixed release exists on the `rsa 0.9` line
- **Impact**: none
- **Lifted by**: a `sqlx` release that drops `rsa 0.9`

### RUSTSEC-2026-0258: h2 0.3.27 - unbounded empty DATA frames (DoS)

**Status**: Accepted Risk (Code Path Not Reachable)
**Affected**: `h2 0.3.27` via `actix-http`, the public API server
**Last-Reviewed**: 2026-12-23 · **Next review**: 2027-03-23

- **Correction (2026-12-23)**: this file used to attribute `h2 0.3.27` to the AWS SDK and to state that actix-web already ran a patched version. That was wrong: the AWS SDK no longer depends on it, and `actix-http` is the only crate that does
- The API does not serve HTTP/2: `main.rs` listens with `bind()`, in clear text and without h2c, so the vulnerable frame handling is not reached. The guard fails if an HTTP/2 listener is added
- No `actix-http` release uses `h2 0.4`
- **Lifted by**: an `actix-http` release on `h2 >= 0.4.16`

### RUSTSEC-2026-0594: cookie 0.16.2 - private cookie nonces repeat after fork

**Status**: Accepted Risk (Function Not Used)
**Severity**: 6.5 (Medium)
**Affected**: `cookie 0.16.2` via `actix-web`
**Last-Reviewed**: 2026-12-23 · **Next review**: 2027-03-23

- Affects only private (encrypted) cookies written by a process that calls `fork()`. KoproGo writes no private cookie and never forks. The guard fails if private cookies appear in `backend/src`
- `actix-web` 4 stays on `cookie 0.16`; the fix is in `0.18.3`
- **Impact**: none
- **Lifted by**: an `actix-web` release on `cookie >= 0.18.3`

### RUSTSEC-2026-0459: libsqlite3-sys 0.30.1 - SQLite CVE-2026-119375

**Status**: Accepted Risk (Not Compiled)
**Severity**: 6.8 (Medium)
**Affected**: `libsqlite3-sys 0.30.1` via `sqlx-sqlite`
**Last-Reviewed**: 2026-12-23 · **Next review**: 2027-03-23

- `sqlx-sqlite` appears in `Cargo.lock` but is never compiled: KoproGo uses PostgreSQL only
- **Impact**: none
- **Lifted by**: a `sqlx` upgrade that brings `libsqlite3-sys >= 0.39`

---

### Dependabot alerts — decisions of 2026-12-23 (#432)

Every alert open on `main` on 2026-12-23, with its decision. "Fixed" means the
patched version is in the lockfile of the 0.1.0 branch. GitHub closes these
alerts only once that branch reaches `main`.

| Package | Advisory | Decision | Reachable in KoproGo? |
| --- | --- | --- | --- |
| `vite` (critical) | CVE-2026-140097 | Fixed, 8.4.5 | Development server only, when exposed to the network. The published site is static |
| `cross-spawn` (high, 2 alerts) | CVE-2026-137197, 137198 | Fixed, no longer in the lockfile | No: Windows only, build tooling |
| `domutils` | CVE-2026-145168 | Fixed, 4.1.2 | Build tooling |
| `css-what` (3 alerts) | CVE-2026-141399, 141400, 141401 | Fixed, 8.1.0 | Build tooling |
| `minimatch` | CVE-2026-140006 | Fixed, 11.0.22 | Build tooling. The other copy, 5.1.9, is outside the affected range (7.4.0 to 11.0.7) |
| `terser` | CVE-2026-140012 | Fixed, 5.51.4 | Build tooling |
| `serialize-javascript` | CVE-2026-115897 | Fixed, 7.1.6 | Build tooling |
| `@vitest/mocker` (2 alerts) | CVE-2026-112949, 112950 | Fixed, 5.1.2 | Test tooling |
| `astro` (2 alerts) | CVE-2026-126361, 126364 | Fixed, 7.5.3 | No: `output: "static"`, no Astro server runs |
| `@astrojs/node` | CVE-2026-126364 | Fixed, 11.2.2. The alert names no patched version, but its range stops at 11.1.11 | No: same reason |
| `@astrojs/svelte` | CVE-2026-126362 | Fixed, 9.1.7 | Static site |
| `rsa` | CVE-2023-49092 | Accepted until 2027-03-23, see RUSTSEC-2023-0071 above | No: never compiled |
| `cookie` | CVE-2026-140014 | Accepted until 2027-03-23, see RUSTSEC-2026-0594 above | No: no private cookie, no `fork()` |

### Dependency updates — the rule

1. Every Dependabot pull request runs the full CI and both audits
   (`.github/workflows/dependances.yml`). Before 2026-12-23 it ran nothing.
2. **Patch and minor**: merged as soon as that run is green. No green run, no merge.
3. **Major**: never merged on a green run alone. A person reads the changelog,
   and during a release freeze the update waits for the next version unless it
   closes a reachable advisory.
4. An alert without a fix gets a written decision with its real exploitability
   here and a review date, at most six months ahead.
5. `npm audit` reads the committed lockfile and includes development
   dependencies, so it reports what Dependabot reports.

Merging is done by a person for now. Automatic merging of patch and minor
updates needs two repository settings first: this run made a required check,
and a dedicated token, because a merge made with the default workflow token
starts no workflow on `feature/dev`.

---

### RESOLVED — accepted risks closed by the 2026-12-23 review

These entries were still listed as accepted although the affected version had left the lockfile.

| Advisory | Was accepted for | State on 2026-12-23 |
| --- | --- | --- |
| RUSTSEC-2025-0111 | `tokio-tar 0.3.1` | crate no longer in `Cargo.lock` |
| RUSTSEC-2026-0049, 0098, 0099, 0104 | `rustls-webpki 0.101.7` | only `0.103.16` remains |
| CVE-2026-32766, RUSTSEC-2026-0112, 0113, 0145 | `astral-tokio-tar 0.5.6` / `0.6.1` | `0.6.4`, no longer reported by `cargo audit` |
| RUSTSEC-2025-0134 | `rustls-pemfile 2.2.0` | crate no longer in `Cargo.lock` |
| RUSTSEC-2026-0002 | `lru 0.12.5` | `0.18.5` |
| RUSTSEC-2026-0187 | `lopdf 0.31.0` | `0.44.0` |
| RUSTSEC-2026-0235 | `rkyv 0.7.46` | crate no longer in `Cargo.lock` |
| Dependabot `h3` | npm build tooling | `npm audit` reports 0 vulnerabilities, development dependencies included |

---

### RESOLVED — npm `devalue` (HIGH, DoS sparse-array) + `svelte` ×4 (MEDIUM, XSS/ReDoS) — closed 2026-05-17

**Status**: Resolved (no longer accepted risk — kept here as closure record, cf. #432)
**Severity**: 1 High + 4 Medium at time of alert
**Date reported**: ~2026-04-30 (GitHub Dependabot on `feature/dev` push)
**Date resolved**: 2026-05-17
**Affected**: `devalue < 5.8.1` (DoS via crafted sparse array), `svelte < 5.55.7` (XSS ×3, ReDoS) — both direct frontend dependencies

**Resolution**: `package.json` ranges (`svelte ^5.55.5`, `devalue >=5.6.4`) already permitted the patched versions, so this was a lockfile-only bump: `npm update svelte devalue` → `svelte 5.55.7`, `devalue 5.8.1`. Verified via `npm audit --omit=dev` (0 vulnerabilities) and `npm run build` (green, no regression). Full detail: `docs/agent-activity/2026-05-17-wbs-b2.md`.

**2026-09-13 re-verification (#432 triage)**: `origin/main`'s `frontend/package-lock.json` resolves `svelte` to `5.57.0` and `devalue` to `5.8.1` — both at or beyond the patched versions above. The fix landed on `main`, not only on `feature/dev` (this had been an open question in the 2026-07-26 triage log). Confirmed by static diff, not a live `npm audit` re-run (no network/npm-registry access in this session).

---

### RESOLVED — npm `@babel/plugin-transform-modules-systemjs` 7.12.0–7.29.0 (arbitrary code on malicious input)

**Status**: Resolved by ordinary dependency drift (was: accepted risk, dev-only, as of 2026-05-17)
**Severity**: High (transitive **devDependency** — Babel transform, build-time only, never shipped to the browser)
**Date accepted**: 2026-05-17 (`npm audit fix` non-force did not resolve it; `--force` would have forced an unrelated breaking major in the build chain, declined per CRITICAL.md)
**Date resolved**: 2026-09-13 (observed during #432 re-triage; resolved by an intervening, unrelated dependency update — not a dedicated action)

**2026-09-13 re-verification (#432 triage)**: `origin/main`'s `frontend/package-lock.json` resolves this package to `7.29.8`, outside the vulnerable `7.12.0–7.29.0` range. No dedicated bump was needed; normal Babel-chain updates carried it past the fix threshold. Confirmed by static diff, not a live `npm audit` re-run.

---

### Monitoring

We actively monitor these advisories and will update dependencies as soon as fixes become available. You can check the current status:

```bash
cd backend && cargo audit
```

To verify these advisories are ignored in CI:

```bash
cat backend/.cargo/audit.toml
```

**Review cadence**: every accepted risk carries its next review date, at most six months ahead. On that day the guard turns red and stays red until someone re-evaluates the entry. Entries are also reviewed at each release cut and whenever `cargo audit` or `npm audit` output changes. Earlier triage: issue #432.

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

Test on your own copy: `make dev` starts one with demonstration data. Do not
test the public demonstration site, do not read or keep the data of others, and
do not degrade a service.

## Security Best Practices for Contributors

### Authentication & Authorization

- **Never commit credentials** to the repository (API keys, passwords, tokens, etc.)
- Use environment variables for sensitive configuration
- Implement proper JWT validation and refresh token rotation
- Follow the principle of least privilege for user roles

### Data Protection

- **GDPR Compliance**: All personal data must be handled according to GDPR
- Encrypt sensitive data at rest (passwords, personal information)
- Use HTTPS for all external communications
- Implement proper data retention and deletion policies

### Input Validation

- **Validate all inputs** at domain layer (entity constructors)
- Sanitize user inputs to prevent injection attacks
- Use prepared statements for all database queries (sqlx)
- Implement rate limiting on API endpoints

### Dependencies

- Regularly run `make audit` to check for vulnerable dependencies
- Keep all dependencies up-to-date
- Review security advisories for Rust crates and npm packages
- Use `cargo audit` in CI/CD pipeline

### Code Review

- All code changes must go through pull request review
- Security-sensitive changes require review by maintainers
- Run `make ci` before pushing (lint + test + audit)
- Use static analysis tools (clippy with `-D warnings`)

### Infrastructure Security

- Keep Docker images up-to-date
- Use minimal base images (Alpine, distroless)
- Run containers with least privileges (non-root user)
- Implement proper logging and monitoring

## Secure Development Workflow

1. **Before Development**
   - Review security requirements
   - Check for existing security patterns in codebase

2. **During Development**
   - Follow hexagonal architecture principles (isolation)
   - Validate inputs at domain boundaries
   - Write tests for security-critical code
   - Never disable security checks

3. **Before Commit**
   - Run `make pre-commit` (format + lint)
   - Check for hardcoded secrets (`git diff`)
   - Review changes for security implications

4. **Before Push**
   - Run `make ci` (lint + test + audit)
   - Ensure all tests pass
   - Review audit report

5. **Pull Request**
   - Describe security implications if any
   - Tag security-sensitive PRs
   - Wait for maintainer review

## Common Vulnerabilities to Avoid

### SQL Injection

❌ **Bad** (vulnerable):
```rust
let query = format!("SELECT * FROM users WHERE email = '{}'", email);
```

✅ **Good** (safe):
```rust
sqlx::query!("SELECT * FROM users WHERE email = $1", email)
```

### Authentication Bypass

❌ **Bad** (no validation):
```rust
pub fn mark_as_paid(&mut self) {
    self.status = PaymentStatus::Paid;
}
```

✅ **Good** (with validation):
```rust
pub fn mark_as_paid(&mut self, user: &User) -> Result<(), String> {
    if !user.can_manage_payments() {
        return Err("Unauthorized".to_string());
    }
    self.status = PaymentStatus::Paid;
    Ok(())
}
```

### Sensitive Data Exposure

❌ **Bad** (exposes password hash):
```rust
#[derive(Serialize)]
pub struct UserResponse {
    pub id: Uuid,
    pub email: String,
    pub password_hash: String, // ❌ Exposed!
}
```

✅ **Good** (no sensitive data):
```rust
#[derive(Serialize)]
pub struct UserResponse {
    pub id: Uuid,
    pub email: String,
    // password_hash excluded
}
```

### Path Traversal

❌ **Bad** (vulnerable):
```rust
let path = format!("uploads/{}", filename);
```

✅ **Good** (validated):
```rust
let filename = Path::new(&filename)
    .file_name()
    .ok_or("Invalid filename")?;
let path = PathBuf::from("uploads").join(filename);
```

## Security Testing

### Unit Tests

Test security-critical logic:

```rust
#[test]
fn test_payment_amount_must_be_positive() {
    let result = Payment::new(Uuid::new_v4(), Decimal::from(-100), ...);
    assert!(result.is_err());
}

#[test]
fn test_unauthorized_user_cannot_mark_paid() {
    let mut payment = create_test_payment();
    let unauthorized_user = create_test_user_without_permissions();

    let result = payment.mark_as_paid(&unauthorized_user);
    assert!(result.is_err());
}
```

### Integration Tests

Test authentication and authorization:

```rust
#[tokio::test]
async fn test_cannot_access_other_org_data() {
    // Create two organizations
    let org1 = create_test_org("org1").await;
    let org2 = create_test_org("org2").await;

    // User from org1 tries to access org2 data
    let org1_user_token = login_as_org_user(&org1).await;
    let response = get_buildings_with_token(&org1_user_token, org2.id).await;

    assert_eq!(response.status(), 403); // Forbidden
}
```

## Security Checklist

Use this checklist for security-sensitive features:

- [ ] Input validation implemented at domain layer
- [ ] Authorization checks implemented for all endpoints
- [ ] Sensitive data excluded from API responses
- [ ] SQL injection prevention (using sqlx prepared statements)
- [ ] XSS prevention (proper encoding in frontend)
- [ ] CSRF tokens implemented for state-changing operations
- [ ] Rate limiting implemented for public endpoints
- [ ] Logging doesn't include sensitive data
- [ ] Error messages don't leak system information
- [ ] Dependencies audited (`make audit` passes)
- [ ] Security tests written and passing
- [ ] Code reviewed by maintainer

## Hall of Fame

We would like to thank the following researchers for responsibly disclosing security vulnerabilities:

- [Your name could be here!]

---

**Last updated**: 2026-12-24 (EXP-11: disclosure channel, delays and supported versions)
