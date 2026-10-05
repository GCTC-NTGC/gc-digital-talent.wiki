# Prod Bugs FY2026-27 Q2

**Fiscal quarter:** FY2026-27 Q2 (Jul–Sep 2026)  
**Generated:** 2026-10-05 from the **Found by** field on [project 8](https://github.com/orgs/GCTC-NTGC/projects/8)  
**Bugs found in prod:** 7 (↓ 8 vs FY2026-27 Q1), plus 6 from HackerOne  
**Per release:** 0.5 (7 bugs, 15 releases)  
**Open at quarter end:** 4

---

## 📉 Bugs reaching prod

Not counting HackerOne. Fixed counts every bug closed that quarter, including ones found earlier.

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#56606c, #eb6834"}}}}%%
xychart-beta
    title "Found in prod (bars) vs fixed (line), per quarter"
    x-axis ["25-26 Q1", "25-26 Q2", "25-26 Q3", "25-26 Q4", "26-27 Q1", "26-27 Q2"]
    y-axis "Bugs" 0 --> 20
    bar [6, 14, 19, 14, 15, 7]
    line [2, 16, 16, 14, 14, 9]
```

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#2a78d6"}}}}%%
xychart-beta
    title "Bugs per release"
    x-axis ["25-26 Q1", "25-26 Q2", "25-26 Q3", "25-26 Q4", "26-27 Q1", "26-27 Q2"]
    y-axis "Bugs per release" 0 --> 2.0
    line [0.55, 1, 1.58, 0.88, 1.5, 0.47]
```

| Quarter | Found in prod | Fixed | Open at quarter end | Releases | Per release | HackerOne |
|---------|--------------:|------:|--------------------:|---------:|------------:|----------:|
| FY2025-26 Q1 | 6 | 2 | 4 | 11 | 0.5 | 0 |
| FY2025-26 Q2 | 14 | 16 | 2 | 14 | 1.0 | 0 |
| FY2025-26 Q3 | 19 | 16 | 5 | 12 | 1.6 | 0 |
| FY2025-26 Q4 | 14 | 14 | 5 | 16 | 0.9 | 6 |
| FY2026-27 Q1 | 15 | 14 | 6 | 10 | 1.5 | 1 |
| **FY2026-27 Q2** | **7** | 9 | 4 | 15 | 0.5 | 6 |

Peak: **19** in FY2025-26 Q3.

---

## 🔎 Who found them

```mermaid
%%{init: {"themeVariables": {"pie1": "#2a78d6", "pie2": "#eb6834", "pie3": "#1baf7a", "pie4": "#eda100", "pie5": "#e87ba4", "pieStrokeColor": "#ffffff", "pieOuterStrokeWidth": "0px", "pieOpacity": "1"}, "pie": {"textPosition": 0.8}}}%%
pie showData title Who found them in FY2026-27 Q2
    "Help desk" : 2
    "Client to dev lead" : 2
    "Prod monitoring" : 2
    "HackerOne" : 6
    "Team testing" : 1
```

```mermaid
%%{init: {"themeVariables": {"pie1": "#2a78d6", "pie2": "#eb6834", "pie3": "#1baf7a", "pie4": "#eda100", "pie5": "#e87ba4", "pieStrokeColor": "#ffffff", "pieOuterStrokeWidth": "0px", "pieOpacity": "1"}, "pie": {"textPosition": 0.8}}}%%
pie showData title Who found them since FY2025-26 Q1
    "Help desk" : 49
    "Client to dev lead" : 4
    "Prod monitoring" : 15
    "HackerOne" : 13
    "Team testing" : 7
```

| Found by | FY2026-27 Q2 | FY2026-27 Q1 | Since FY2025-26 Q1 | Median days to close |
|----------|------:|------:|------:|------:|
| Help desk | 2 | 8 | 49 | 4 |
| Client to dev lead | 2 | – | 4 | 5.5 |
| Prod monitoring | 2 | 5 | 15 | 2 |
| HackerOne | 6 | 1 | 13 | 1 |
| Team testing | 1 | 2 | 7 | 4 |
| **Total** | **13** | **16** | **88** | |

### What kind of bug (since FY2025-26 Q1)

```mermaid
%%{init: {"themeVariables": {"pie1": "#2a78d6", "pie2": "#eb6834", "pie3": "#1baf7a", "pie4": "#eda100", "pie5": "#e87ba4", "pie6": "#4a3aa7", "pieStrokeColor": "#ffffff", "pieOuterStrokeWidth": "0px", "pieOpacity": "1"}, "pie": {"textPosition": 0.8}}}%%
pie showData title Bug kind since FY2025-26 Q1
    "Functional failure" : 55
    "Performance" : 5
    "Noisy logs" : 5
    "Sign-in and availability" : 4
    "Security" : 17
    "UI polish" : 2
```

| Found by | Functional failure | Performance | Noisy logs | Sign-in and availability | Security | Config | UI polish | Total |
|----------|------:|------:|------:|------:|------:|------:|------:|------:|
| Help desk | 44 | 2 | – | – | 2 | – | 1 | 49 |
| Client to dev lead | 1 | 2 | – | 1 | – | – | – | 4 |
| Prod monitoring | 6 | 1 | 4 | 3 | 1 | – | – | 15 |
| HackerOne | – | – | – | – | 13 | – | – | 13 |
| Team testing | 4 | – | 1 | – | 1 | – | 1 | 7 |
| **Total** | **55** | **5** | **5** | **4** | **17** | **0** | **2** | **88** |

---

## 🐛 Bugs found in FY2026-27 Q2

| Issue | Found by | Kind | Status | Title |
|-------|----------|------|--------|-------|
| [#17329](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17329) | Client to dev lead | Functional failure | Closed 2026-07-07 | [PROD] Some Talent Requests have incorrect status after running SyncTalentRequests script |
| [#17468](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17468) | Client to dev lead | Performance | Closed 2026-07-21 | Prod \| No candidates found when removing workstream filter |
| [#17715](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17715) | Team testing | Functional failure | Closed 2026-08-14 | UAT & Prod \| Talent Nominations download fail |
| [#17840](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17840) | Prod monitoring | Sign-in and availability | Open | Prod - HTTP 500s on /app/gcdt persist after Pusher token fix |
| [#17844](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17844) | Prod monitoring | Functional failure | Open | Overflow issue in prod with annualBudgetAllocation data type |
| [#17926](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17926) | Help desk | Functional failure | Closed 2026-09-04 | Talent nominations: UAT issues identified during guide validation |
| [#17970](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17970) | HackerOne | Security | Open | Security finding (details kept private) |
| [#18024](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18024) | Help desk | Functional failure | Closed 2026-09-17 | Allow special applications without extending the process closing date |
| [#18140](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18140) | HackerOne | Security | Closed 2026-09-25 | Security finding (details kept private) |
| [#18141](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18141) | HackerOne | Security | Closed 2026-09-25 | Security finding (details kept private) |
| [#18142](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18142) | HackerOne | Security | Closed 2026-09-25 | Security finding (details kept private) |
| [#18143](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18143) | HackerOne | Security | Closed 2026-09-28 | Security finding (details kept private) |
| [#18144](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18144) | HackerOne | Security | Closed 2026-09-25 | Security finding (details kept private) |

---

## 📂 Open right now

- [#14707](https://github.com/GCTC-NTGC/gc-digital-talent/issues/14707) · Help desk · Unable to save text fields when using certain characters (FR & EN) · open since 2025-09-25
- [#15851](https://github.com/GCTC-NTGC/gc-digital-talent/issues/15851) · Help desk · Non-GC employees are able to apply to internal processes (only the work email needed). · open since 2026-02-13
- [#17840](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17840) · Prod monitoring · Prod - HTTP 500s on /app/gcdt persist after Pusher token fix · open since 2026-08-24
- [#17844](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17844) · Prod monitoring · Overflow issue in prod with annualBudgetAllocation data type · open since 2026-08-24
- [#17970](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17970) · HackerOne · Security finding (details kept private) · open since 2026-09-03

---

## ✅ Quarterly review

- [ ] Every prod bug filed in FY2026-27 Q2 has **Found by** set on the board
- [ ] Bug kind sorted for every bug in FY2026-27 Q2
- [ ] Open bugs above have an owner and a target release
- [ ] Repeats of an earlier bug are linked to the original issue

---

## 📋 Notes

- **Found by** options: Help desk (issue has the `help desk` label), Client to dev lead, Prod monitoring, HackerOne, Team testing.
- Bug kind comes from reading each issue. HackerOne findings show as security findings without details.
- Releases include patch releases. Archived board items and the CVD-019 parent issue are left out.
- Quarters are Government of Canada fiscal quarters (fiscal year starts April 1).
- In early 2025 few bugs had an issue type, so FY2025-26 Q1 undercounts.
