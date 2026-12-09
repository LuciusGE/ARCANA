# Security Policy

**ARCANA — The Open Digital Library of Esoteric Manuscripts**

ARCANA is a data-and-documentation repository with a small amount of Python tooling
and CI. It does not run a service, hold user accounts, or store personal data. The
security surface is therefore small — but not empty, because the repository executes
code in CI, processes untrusted files, and must not become a vector for leaked
credentials.

---

## 1. What counts as a security issue here

Please report:

- **Leaked credentials** — an API key, access token, private key, institutional
  login, `.env` file or session cookie committed to the repository or its history.
  This is the highest-priority class for this project, because institutional
  credentials would compromise a library's systems, not just ours.
- **Malicious or compromised dependency** — a package, action or tool referenced by
  `tools/**` or `.github/workflows/**` that has been typosquatted, hijacked, or
  pinned to a compromised version.
- **CI code execution** — a workflow configuration that lets a pull request from a
  fork execute arbitrary code with repository write permissions, exfiltrate secrets,
  or modify the default branch.
- **Path traversal, command injection, unsafe deserialisation, or unbounded resource
  consumption** in `tools/` scripts that process contributor-supplied files
  (JSON, XML, TEI, manifests).
- **XML external entity (XXE) or schema poisoning** — a TEI or IIIF input crafted to
  make a parser fetch remote resources or read local files.
- **Cross-site scripting** — only relevant if an HTML rendering step is ever added to
  the toolchain; report it if you find one.
- **Rights/legal issues** are **not** security issues — see §5.

## 2. How to report

**Preferred:** GitHub's private vulnerability reporting.

1. Go to the repository's **Security** tab.
2. Choose **Report a vulnerability**.
3. Describe the issue, the affected file or workflow, the impact, and — if you have
   one — a minimal reproduction.

This channel is private between you and the maintainer, creates a tracked advisory,
and gives a place to coordinate a fix and a disclosure date.

**If private reporting is unavailable** (for example because the advisory feature is
not enabled), open a `general-proposal` issue containing only the sentence
*"Security report — please contact me privately"* and no technical detail, and a
private channel will be opened. Do not post the details in a public issue.

**No security email address is published.** A single-maintainer project cannot
promise that a published inbox is monitored, private, or durable, and an unmonitored
security inbox is a liability dressed as a courtesy.

## 3. What to expect

These are intentions, stated honestly for an unfunded project, not contractual
commitments:

| Stage | Target |
|---|---|
| Acknowledgement of report | within 7 days |
| Initial assessment (severity, affected versions) | within 14 days |
| Fix or mitigation for a leaked credential | immediately — the credential is revoked and history rewritten |
| Fix for a tooling vulnerability | within 30 days for high severity, best effort otherwise |
| Public disclosure | coordinated with the reporter; credit given unless anonymity is requested |

If the project cannot fix an issue in a reasonable time, that will be said plainly
rather than left silent.

## 4. Handling of leaked credentials

If a credential is committed:

1. The credential is **revoked at the source first** — rotating it is the fix; deleting
   the commit is not. Rewriting history leaves the secret in every clone and fork.
2. The maintainer is notified of the incident and records it in the advisory.
3. Repository history may then be rewritten to remove the value, with a note in
   `CHANGELOG.md` that history was rewritten and why — history rewriting is otherwise
   prohibited by `DATA_POLICY.md` §10.
4. If the credential belongs to a third party (a library, a cloud service), that party
   is informed.

Never test a discovered credential, and never use it to access anything. Report,
revoke, stop.

## 5. Rights and legal concerns are not security reports

Copyright questions, takedown requests, disputed attributions, and requests to remove
material belong in `RIGHTS_POLICY.md` §10:

- open a `rights-review` issue, or
- use the private channel above if the matter involves personal data or a sensitive
  dispute.

Do not route a rights complaint through the security advisory process; it will be
redirected, and time will be lost.

## 6. Scope and safe harbour

**In scope:** this repository, its GitHub configuration (workflows, actions, branch
protection, issue forms), and the scripts in `tools/`.

**Out of scope:** the holding institutions' websites and APIs (report those to the
institution); GitHub itself; vulnerabilities requiring an attacker to already control
the maintainer's machine or GitHub account.

ARCANA will not pursue or retaliate against anyone who reports a vulnerability in good
faith, follows this policy, and does not access, modify or exfiltrate data beyond what
is necessary to demonstrate the issue. There is no bug bounty and no payment; there is
credit, if you want it.

## 7. Hardening already in place

- No credentials in the repository; `.gitignore` blocks common credential filenames.
- Workflows use least-privilege permissions (`contents: read`) and reference pinned major
  versions of official actions. Full SHA pinning is adopted before the first public release.
- No workflow runs untrusted pull-request code with repository secrets.
- The validator uses the Python standard library for all parsing of contributor input,
  avoiding heavyweight parsers with a history of XXE issues.
- Dependencies, where used, are pinned and few, per `CONTRIBUTING.md` §8.

---

*Version 1.0 · adopted 2026-12-09*
