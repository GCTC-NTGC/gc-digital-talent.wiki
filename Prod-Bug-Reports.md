# Prod Bug Reports

Quarterly report on bugs found in prod, by Government of Canada fiscal quarter (the fiscal year starts April 1). Built from the **Found by**, **Found in** and **Bug type** fields on [project 8](https://github.com/orgs/GCTC-NTGC/projects/8). Every count on a report links to the board, filtered to those exact issues.

**Per release** is bugs found in prod ÷ full releases (vX.Y.0). HackerOne and accessibility audit findings are outside reports, shown separately.

| Fiscal quarter | Found in prod | Per release | Open at quarter end | HackerOne |
|----------------|--------------:|------------:|--------------------:|----------:|
| [FY2026-27 Q2](Prod-Bugs-FY2026-27-Q2) | [8](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | 1.1 | 7 | 6 |

## Regenerating

After changing a field on the board, or once a fiscal quarter ends, run this from a checkout of this wiki, then commit and push:

```sh
python3 _tools/prod_bug_report.py .
```

It writes the page for the last finished quarter and adds or updates its row above. Use `--quarter "FY2026-27 Q2"` to redo a specific quarter.
