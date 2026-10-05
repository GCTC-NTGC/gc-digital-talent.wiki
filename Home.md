# GC Digital Talent — Release Wiki

Internal release notes, deployment runbooks, and test plans. Separate from the [official GitHub Releases page](https://github.com/GCTC-NTGC/gc-digital-talent/releases).

## Prod Bug Reports

Quarterly report on bugs found in prod, by Government of Canada fiscal quarter. Built from the **Found by**, **Found in** and **Bug type** fields on [project 8](https://github.com/orgs/GCTC-NTGC/projects/8). Every count links to the board.

To regenerate after changing a field on the board, run `python3 _tools/prod_bug_report.py .` from a checkout of this wiki, then commit and push.

| Fiscal quarter | Found in prod | Per release | Open at quarter end | HackerOne |
|----------------|--------------:|------------:|--------------------:|----------:|
| [FY2026-27 Q2](Prod-Bugs-FY2026-27-Q2) | [8](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | 0.5 | 7 | 6 |

## Releases

| Version | Date | Type | Risky Rollback | Deployment Steps |
|---------|------|------|---------------|-----------------|
| [v2.82.0](v2.82.0) | 2026-09-25 | Minor (BREAKING schema) | ⚠️ Check | ✅ Yes |
| [v2.81.1](v2.81.1) | 2026-09-17 | Patch | ✅ Yes | — |
| [v2.81.0](v2.81.0) | 2026-09-10 | Minor (BREAKING schema) | ⚠️ Check | ✅ Yes |
| [v2.80.1](v2.80.1) | 2026-09-08 | Patch | ✅ No migrations | — |
| [v2.80.0](v2.80.0) | 2026-08-28 | Minor (BREAKING schema) | ⚠️ Check | ✅ Yes |
| [v2.79.0](v2.79.0) | 2026-08-14 | Minor (BREAKING schema) | ⚠️ Check | — |
| [v2.78.0](v2.78.0) | 2026-08-04 | Minor (BREAKING schema) | ⚠️ Check | ✅ Yes |
| [v2.77.5](v2.77.5) | 2026-07-28 | Patch | ⚠️ Check | — |
| [v2.75.3](v2.75.3) | 2026-07-07 | Patch | ✅ No migrations | — |
| [v2.77.0](v2.77.0) | 2026-07-17 | Minor (BREAKING schema) | ⛔ Yes | ✅ Yes |
| [v2.76.1](v2.76.1) | 2026-07-08 | Minor (BREAKING schema) | ⚠️ Check | — |
| [v2.76.0](v2.76.0) | 2026-07-03 | Minor (BREAKING schema) | ⚠️ Check | ✅ Yes |
| [v2.75.1](v2.75.1) | 2026-06-26 | Minor (BREAKING schema) | ⚠️ Check | ✅ Yes |
| [v2.74.2](v2.74.2) | 2026-06-24 | Minor | ✅ No migrations | — |
| [v2.75.0](v2.75.0) | 2026-06-19 | Minor (BREAKING schema) | ⚠️ Check | ✅ Yes |
| [v2.74.0](v2.74.0) | 2026-06-05 | Minor (BREAKING schema) | ⚠️ Check | ✅ Yes |
| [v2.73.0](v2.73.0) | 2026-05-22 | Minor (BREAKING schema) | ⛔ Yes | — |
| [v2.72.2](v2.72.2) | 2026-05-15 | Minor | ✅ No migrations | — |
| [v2.72.0](v2.72.0) | 2026-05-08 | Minor (BREAKING schema) | ⛔ Yes | ✅ Yes |
| [v2.71.0](v2.71.0) | 2026-04-28 | Minor (BREAKING schema) | ⛔ Yes | ✅ Yes |
| [v2.70.0](v2.70.0) | 2026-04-14 | Minor | ⛔ Yes | ✅ Yes |

