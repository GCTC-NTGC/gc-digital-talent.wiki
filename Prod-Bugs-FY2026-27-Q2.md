# Prod Bugs FY2026-27 Q2

**Fiscal quarter:** FY2026-27 Q2 (Jul–Sep 2026)  
**Generated:** 2026-10-05 from the **Found by**, **Found in** and **Bug type** fields on [project 8](https://github.com/orgs/GCTC-NTGC/projects/8)  
**Bugs found in prod:** [8](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) (↓ 10 vs FY2026-27 Q1), plus [6](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) from HackerOne and – from the accessibility audit  
**Per release:** 0.5 (8 bugs, 15 releases)  
**Open at quarter end:** 6

> Every count links to the Bug Report board filtered to those exact issues. Fix a wrong value on the board and the next run picks it up.

---

## 📈 Trend since FY2025-26 Q1

### Bugs reaching prod

**Found in prod** and **Per release** leave out HackerOne and the accessibility audit, which are outside reports: they measure what releases let through. **Fixed**, **Closed, not fixed** and **Open** include everything, so each row adds up: open last quarter + found + HackerOne + accessibility audit − fixed − closed, not fixed = open at quarter end. They count issues closed that quarter, including ones found earlier. **Closed, not fixed** means closed as not planned or as a duplicate.

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#56606c, #eb6834"}}}}%%
xychart-beta
    title "All prod bugs found, incl. outside reports (bars) vs fixed (line)"
    x-axis ["25-26 Q1", "25-26 Q2", "25-26 Q3", "25-26 Q4", "26-27 Q1", "26-27 Q2"]
    y-axis "Bugs" 0 --> 24
    bar [10, 17, 22, 21, 19, 14]
    line [2, 16, 18, 18, 11, 13]
```

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#2a78d6"}}}}%%
xychart-beta
    title "Bugs per release (not counting outside reports)"
    x-axis ["25-26 Q1", "25-26 Q2", "25-26 Q3", "25-26 Q4", "26-27 Q1", "26-27 Q2"]
    y-axis "Bugs per release" 0 --> 2.0
    line [0.73, 1.21, 1.83, 0.94, 1.8, 0.53]
```

| Quarter | Found in prod | HackerOne | Accessibility audit | Fixed | Closed, not fixed | Open at quarter end | Releases | Per release |
|---------|--------------:|----------:|--------------------:|------:|------------------:|--------------------:|---------:|------------:|
| FY2025-26 Q1 | [8](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2025-06-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | – | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2025-06-30%20found-by%3A%22Accessibility%20audit%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | 2 | 2 | 6 | 11 | 0.7 |
| FY2025-26 Q2 | [17](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-07-01..2025-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | – | – | 16 | 1 | 6 | 14 | 1.2 |
| FY2025-26 Q3 | [22](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-10-01..2025-12-31%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | – | – | 18 | 2 | 8 | 12 | 1.8 |
| FY2025-26 Q4 | [15](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-01-01..2026-03-31%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | [6](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-01-01..2026-03-31%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | – | 18 | 6 | 5 | 16 | 0.9 |
| FY2026-27 Q1 | [18](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | – | 11 | 7 | 6 | 10 | 1.8 |
| **FY2026-27 Q2** | [**8**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | [6](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | – | 13 | 1 | 6 | 15 | 0.5 |

Peak: **22** in FY2025-26 Q3.

### Who found them since FY2025-26 Q1

```mermaid
%%{init: {"themeVariables": {"pie1": "#2a78d6", "pie2": "#eb6834", "pie3": "#1baf7a", "pie4": "#eda100", "pie5": "#e87ba4", "pie6": "#008300", "pieStrokeColor": "#ffffff", "pieOuterStrokeWidth": "0px", "pieOpacity": "1"}, "pie": {"textPosition": 0.8}}}%%
pie showData title Who found them since FY2025-26 Q1
    "Help desk" : 47
    "Client to dev lead" : 8
    "Prod monitoring" : 20
    "HackerOne" : 13
    "Smoke testing" : 13
    "Accessibility audit" : 2
```

| Found by | Bugs | Median days to close (fixed or not) |
|----------|-----:|------:|
| Help desk | [47](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | 4 |
| Client to dev lead | [8](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Client%20to%20dev%20lead%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | 6 |
| Prod monitoring | [20](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | 7 |
| HackerOne | [13](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | 1 |
| Smoke testing | [13](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | 7 |
| Accessibility audit | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Accessibility%20audit%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | 255 |
| **Total** | [**103**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22HackerOne%22%2C%22Smoke%20testing%22%2C%22Accessibility%20audit%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | |

### Bug type since FY2025-26 Q1

```mermaid
%%{init: {"themeVariables": {"pie1": "#2a78d6", "pie2": "#eb6834", "pie3": "#1baf7a", "pie4": "#eda100", "pie5": "#e87ba4", "pie6": "#4a3aa7", "pie7": "#9085e9", "pie8": "#848b94", "pieStrokeColor": "#ffffff", "pieOuterStrokeWidth": "0px", "pieOpacity": "1"}, "pie": {"textPosition": 0.8}}}%%
pie showData title Bug type since FY2025-26 Q1
    "Functional failure" : 59
    "Performance" : 7
    "Noisy logs" : 10
    "Sign-in and availability" : 4
    "Security" : 17
    "UI polish" : 3
    "Accessibility" : 2
    "Unclassified" : 1
```

| Found by | Functional failure | Performance | Noisy logs | Sign-in and availability | Security | Config | UI polish | Accessibility | Unclassified | Total |
|----------|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|
| Help desk | [42](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%20bug-type%3A%22Functional%20failure%22) | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%20bug-type%3A%22Performance%22) | – | – | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%20bug-type%3A%22Security%22) | – | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%20bug-type%3A%22UI%20polish%22) | – | – | [47](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) |
| Client to dev lead | [3](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Client%20to%20dev%20lead%22%20bug-type%3A%22Functional%20failure%22) | [3](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Client%20to%20dev%20lead%22%20bug-type%3A%22Performance%22) | – | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Client%20to%20dev%20lead%22%20bug-type%3A%22Sign-in%20and%20availability%22) | – | – | – | – | 1 | [8](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Client%20to%20dev%20lead%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) |
| Prod monitoring | [6](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Functional%20failure%22) | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Performance%22) | [9](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Noisy%20logs%22) | [3](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Sign-in%20and%20availability%22) | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Security%22) | – | – | – | – | [20](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) |
| HackerOne | – | – | – | – | [13](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Security%22) | – | – | – | – | [13](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) |
| Smoke testing | [8](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22) | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22Performance%22) | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22Noisy%20logs%22) | – | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22Security%22) | – | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22UI%20polish%22) | – | – | [13](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) |
| Accessibility audit | – | – | – | – | – | – | – | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Accessibility%20audit%22%20bug-type%3A%22Accessibility%22) | – | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Accessibility%20audit%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) |
| **Total** | [**59**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22HackerOne%22%2C%22Smoke%20testing%22%2C%22Accessibility%20audit%22%20bug-type%3A%22Functional%20failure%22) | [**7**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22HackerOne%22%2C%22Smoke%20testing%22%2C%22Accessibility%20audit%22%20bug-type%3A%22Performance%22) | [**10**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22HackerOne%22%2C%22Smoke%20testing%22%2C%22Accessibility%20audit%22%20bug-type%3A%22Noisy%20logs%22) | [**4**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22HackerOne%22%2C%22Smoke%20testing%22%2C%22Accessibility%20audit%22%20bug-type%3A%22Sign-in%20and%20availability%22) | [**17**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22HackerOne%22%2C%22Smoke%20testing%22%2C%22Accessibility%20audit%22%20bug-type%3A%22Security%22) | – | [**3**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22HackerOne%22%2C%22Smoke%20testing%22%2C%22Accessibility%20audit%22%20bug-type%3A%22UI%20polish%22) | [**2**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22HackerOne%22%2C%22Smoke%20testing%22%2C%22Accessibility%20audit%22%20bug-type%3A%22Accessibility%22) | **1** | [**103**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22HackerOne%22%2C%22Smoke%20testing%22%2C%22Accessibility%20audit%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) |

---

## 🗓️ FY2026-27 Q2 at a glance

### Who found them in FY2026-27 Q2

```mermaid
%%{init: {"themeVariables": {"pie1": "#eb6834", "pie2": "#1baf7a", "pie3": "#eda100", "pieStrokeColor": "#ffffff", "pieOuterStrokeWidth": "0px", "pieOpacity": "1"}, "pie": {"textPosition": 0.8}}}%%
pie showData title Who found them in FY2026-27 Q2
    "Client to dev lead" : 4
    "Prod monitoring" : 4
    "HackerOne" : 6
```

| Found by | FY2026-27 Q2 | FY2026-27 Q1 |
|----------|------:|------:|
| Help desk | – | [8](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20found-by%3A%22Help%20desk%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) |
| Client to dev lead | [4](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22Client%20to%20dev%20lead%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | – |
| Prod monitoring | [4](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | [6](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) |
| HackerOne | [6](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) |
| Smoke testing | – | [4](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) |
| Accessibility audit | – | – |
| **Total** | [**14**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22HackerOne%22%2C%22Smoke%20testing%22%2C%22Accessibility%20audit%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) | [**19**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22HackerOne%22%2C%22Smoke%20testing%22%2C%22Accessibility%20audit%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22) |

### Bugs found in FY2026-27 Q2

| Issue | Found by | Bug type | Status | Title |
|-------|----------|----------|--------|-------|
| [#17329](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17329) | Client to dev lead | Functional failure | Closed 2026-07-07 | [PROD] Some Talent Requests have incorrect status after running SyncTalentRequests script |
| [#17468](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17468) | Client to dev lead | Performance | Closed 2026-07-21 | Prod \| No candidates found when removing workstream filter |
| [#17615](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17615) | Prod monitoring | Noisy logs | Open | Azure logs every message at the ERROR level |
| [#17632](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17632) | Client to dev lead | Functional failure | Closed 2026-08-24 | Missing development program info in nominations download for some users |
| [#17715](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17715) | Client to dev lead | Functional failure | Closed 2026-08-14 | UAT & Prod \| Talent Nominations download fail |
| [#17840](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17840) | Prod monitoring | Sign-in and availability | Open | Prod - HTTP 500s on /app/gcdt persist after Pusher token fix |
| [#17844](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17844) | Prod monitoring | Functional failure | Open | Overflow issue in prod with annualBudgetAllocation data type |
| [#17970](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17970) | HackerOne | Security | Open | Security finding (details kept private) |
| [#18018](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18018) | Prod monitoring | Noisy logs | Closed 2026-09-22 | [Bug] Logging "Unexpected classification" |
| [#18140](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18140) | HackerOne | Security | Closed 2026-09-25 | Security finding (details kept private) |
| [#18141](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18141) | HackerOne | Security | Closed 2026-09-25 | Security finding (details kept private) |
| [#18142](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18142) | HackerOne | Security | Closed 2026-09-25 | Security finding (details kept private) |
| [#18143](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18143) | HackerOne | Security | Closed 2026-09-28 | Security finding (details kept private) |
| [#18144](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18144) | HackerOne | Security | Closed 2026-09-25 | Security finding (details kept private) |

---

## 📂 Open right now

- [#14707](https://github.com/GCTC-NTGC/gc-digital-talent/issues/14707) · Help desk · Unable to save text fields when using certain characters (FR & EN) · open since 2025-09-25
- [#15851](https://github.com/GCTC-NTGC/gc-digital-talent/issues/15851) · Help desk · Non-GC employees are able to apply to internal processes (only the work email needed). · open since 2026-02-13
- [#17615](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17615) · Prod monitoring · Azure logs every message at the ERROR level · open since 2026-07-30
- [#17840](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17840) · Prod monitoring · Prod - HTTP 500s on /app/gcdt persist after Pusher token fix · open since 2026-08-24
- [#17844](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17844) · Prod monitoring · Overflow issue in prod with annualBudgetAllocation data type · open since 2026-08-24
- [#17970](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17970) · HackerOne · Security finding (details kept private) · open since 2026-09-03

---

## 🔍 Not counted yet

These look like prod bugs but aren't in the numbers above. Counts will change once they're settled.

**Archived on the board** (can't be tagged, so left out):

- [#13344](https://github.com/GCTC-NTGC/gc-digital-talent/issues/13344) · 404s seen in prod logs (Prod monitoring)
- [#13446](https://github.com/GCTC-NTGC/gc-digital-talent/issues/13446) · GraphiQL not loading in prod (Smoke testing)
- [#13517](https://github.com/GCTC-NTGC/gc-digital-talent/issues/13517) · GraphiQL not working on prod site (Smoke testing)
- [#13592](https://github.com/GCTC-NTGC/gc-digital-talent/issues/13592) · Dark mode colour contrast on the IAP page, mentions prod (Accessibility audit)

**Waiting for a decision** (6):

- [#16082](https://github.com/GCTC-NTGC/gc-digital-talent/issues/16082) · French copy errors "reported by a client", filed by the help desk without the label: Help desk?
- [#16475](https://github.com/GCTC-NTGC/gc-digital-talent/issues/16475) · Ambiguous column error on keyword search plus Excel download in prod: opened by gobyrne in prod. Client to dev lead if gobyrne is Gray?
- [#17188](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17188) · Download full dataset not working for the Digital community: opened by gobyrne in prod. Client to dev lead if gobyrne is Gray?
- [#17634](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17634) · Hydration mismatch on every page load, opened by Peter: seen in prod or found in code?
- [#17987](https://github.com/GCTC-NTGC/gc-digital-talent/issues/17987) · Duplicate ApplicationInsights instance on IAP pages, opened by Peter: seen in prod or found in code?
- [#18007](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18007) · PreviewList styling on the job templates page: found in prod?

**Closed without a fix** (counted as found, and as closed, not fixed):

- [#13600](https://github.com/GCTC-NTGC/gc-digital-talent/issues/13600) · duplicate · Prod - Talent placement tab timing out with 50 users
- [#13763](https://github.com/GCTC-NTGC/gc-digital-talent/issues/13763) · duplicate · Talent placement tab got really slow
- [#14070](https://github.com/GCTC-NTGC/gc-digital-talent/issues/14070) · not planned · “Government employee information” section disappears from profiles.
- [#14635](https://github.com/GCTC-NTGC/gc-digital-talent/issues/14635) · not planned · Step no is different in assessment plan vs candidates table
- [#14884](https://github.com/GCTC-NTGC/gc-digital-talent/issues/14884) · duplicate · Unexpected Classification
- [#15110](https://github.com/GCTC-NTGC/gc-digital-talent/issues/15110) · not planned · GC employee toggle switched off in GC employee profiles.
- [#15229](https://github.com/GCTC-NTGC/gc-digital-talent/issues/15229) · duplicate · Prod logs - not a valid UUID
- [#15237](https://github.com/GCTC-NTGC/gc-digital-talent/issues/15237) · not planned · Can't update classification to Autre/Other if existing level is higher than 01.
- [#15652](https://github.com/GCTC-NTGC/gc-digital-talent/issues/15652) · not planned · Contact form seems to fail when the message includes apostrophes or double quotes
- [#15884](https://github.com/GCTC-NTGC/gc-digital-talent/issues/15884) · not planned · Unique violation error in prod
- [#15937](https://github.com/GCTC-NTGC/gc-digital-talent/issues/15937) · not planned · "Disqualified pending decision" status got reverted to "To assess"
- [#16220](https://github.com/GCTC-NTGC/gc-digital-talent/issues/16220) · not planned · Prod bug \| Inconsistent font sizes between Nomination subheadings and Career Experience
- [#16476](https://github.com/GCTC-NTGC/gc-digital-talent/issues/16476) · duplicate · Prod syntax error in console
- [#16564](https://github.com/GCTC-NTGC/gc-digital-talent/issues/16564) · duplicate · Prod logs: ERROR:  column reference "id" is ambiguous
- [#16591](https://github.com/GCTC-NTGC/gc-digital-talent/issues/16591) · not planned · Cannot manually add user to closed process
- [#16619](https://github.com/GCTC-NTGC/gc-digital-talent/issues/16619) · not planned · New users land on homepage (not Getting Started) after setting up GCKey.
- [#16869](https://github.com/GCTC-NTGC/gc-digital-talent/issues/16869) · not planned · Contact form seems to fail for specific sentence patterns (not related to non-ASCII characters)
- [#16969](https://github.com/GCTC-NTGC/gc-digital-talent/issues/16969) · not planned · Talent requests: filters show "Unknown error" and users cannot update status ("Talent sent")
- [#18018](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18018) · not planned · [Bug] Logging "Unexpected classification"

---

## 📋 Notes

- **Found by:** Help desk (issue has the `help desk` label, or was opened by help desk staff), Client to dev lead, Prod monitoring (prod logs or Azure Monitor), HackerOne, Smoke testing (a team member testing in prod), Accessibility audit (only findings that mention prod; audit findings in UAT have Found in = UAT).
- **Found in:** Prod, UAT or Local. Only Prod is counted here; UAT and Local issues are tracked on the board.
- **Bug type:** set by reading each issue. Feature requests are left out. HackerOne findings show without details.
- **How prod bugs were found for this report:** the `help desk` label, "Prod" in the title, HackerOne and `security` issues, issues opened by the help desk, and a keyword search of every Bug for prod, production, talent.canada.ca, Azure, client and "reported by". A bug only counts once **Found by** is set on the board.
- Releases include patch releases. Archived board items are left out.
- Quarters are Government of Canada fiscal quarters (fiscal year starts April 1).
