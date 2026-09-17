# GC Digital Talent — Release Wiki

Internal release notes, deployment runbooks, and test plans. Separate from the [official GitHub Releases page](https://github.com/GCTC-NTGC/gc-digital-talent/releases).

## Releases

| Version | Date | Type | Risky Rollback | Deployment Steps |
|---------|------|------|---------------|-----------------|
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

## How to use this wiki

- **Before deploying** — read the Risky Rollback section and run any pre-flight SQL checks listed
- **During deployment** — work through the Deployment Steps checklist in order
- **After deployment** — use the Test Plan for UAT sign-off

## Structure

```
Home                        ← this page (release index)
v2.81.1                     ← full analysis per release
v2.81.0                     ← full analysis per release
v2.80.1                     ← full analysis per release
v2.80.0                     ← full analysis per release
v2.79.0                     ← full analysis per release
v2.78.0                     ← full analysis per release
v2.77.5                     ← full analysis per release
v2.75.3                     ← full analysis per release
v2.77.0                     ← full analysis per release
v2.76.1                     ← full analysis per release
v2.76.0                     ← full analysis per release
v2.75.1                     ← full analysis per release
v2.74.2                     ← full analysis per release
v2.75.0                     ← full analysis per release
v2.74.0                     ← full analysis per release
v2.73.0                     ← full analysis per release
v2.72.2                     ← full analysis per release
v2.72.0                     ← full analysis per release
v2.71.0
v2.70.0
Runbooks/Rollback-Procedure ← decision tree, per-release safety table, restore steps
```
