# Prod Bugs FY2026-27 Q2

**Fiscal quarter:** FY2026-27 Q2 (Jul–Sep 2026)  
**Generated:** 2026-10-05 from the **Found by**, **Found in** and **Bug type** fields on [project 8](https://github.com/orgs/GCTC-NTGC/projects/8)  
**Bugs found in prod:** [8](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) (↓ 6 vs FY2026-27 Q1), plus [6](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) from HackerOne and – from the accessibility audit  
**Per release:** 1.1 (8 bugs, 7 full releases)  
**Patch releases:** 8  
**Open at quarter end:** 7

> Every count links to the Bug Report board filtered to those exact issues. Fix a wrong value on the board and the next run picks it up.

---

## 📈 Trend since FY2025-26 Q1

### Bugs reaching prod

**Found in prod** and **Per release** leave out HackerOne and the accessibility audit, which are outside reports: they measure what releases let through. **Fixed** and **Open** include everything, so each row adds up: open last quarter + found + HackerOne + accessibility audit − fixed = open at quarter end. Fixed counts bugs fixed that quarter, including ones found earlier.

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#56606c, #eb6834"}}}}%%
xychart-beta
    title "All prod bugs found, incl. outside reports (bars) vs fixed (line)"
    x-axis ["25-26 Q1", "25-26 Q2", "25-26 Q3", "25-26 Q4", "26-27 Q1", "26-27 Q2"]
    y-axis "Bugs" 0 --> 20
    bar [8, 15, 18, 18, 15, 14]
    line [2, 16, 18, 19, 12, 14]
```

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#2a78d6"}}}}%%
xychart-beta
    title "Bugs per full release (not counting outside reports)"
    x-axis ["25-26 Q1", "25-26 Q2", "25-26 Q3", "25-26 Q4", "26-27 Q1", "26-27 Q2"]
    y-axis "Bugs per release" 0 --> 5
    line [1, 2.5, 4.5, 2, 4.67, 1.14]
```

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#eb6834"}}}}%%
xychart-beta
    title "Patch releases per quarter"
    x-axis ["25-26 Q1", "25-26 Q2", "25-26 Q3", "25-26 Q4", "26-27 Q1", "26-27 Q2"]
    y-axis "Patch releases" 0 --> 10
    bar [5, 8, 8, 10, 7, 8]
```

| Quarter | Found in prod | HackerOne | Accessibility audit | Fixed | Open at quarter end | Full releases | Per release | Patch releases |
|---------|--------------:|----------:|--------------------:|------:|--------------------:|---------:|------------:|---------------:|
| FY2025-26 Q1 | [6](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2025-06-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2025-06-30%20found-by%3A%22Accessibility%20audit%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | 2 | 6 | 6 | 1.0 | 5 |
| FY2025-26 Q2 | [15](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-07-01..2025-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | – | 16 | 5 | 6 | 2.5 | 8 |
| FY2025-26 Q3 | [18](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-10-01..2025-12-31%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | – | 18 | 5 | 4 | 4.5 | 8 |
| FY2025-26 Q4 | [12](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-01-01..2026-03-31%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [6](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-01-01..2026-03-31%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | 19 | 4 | 6 | 2.0 | 10 |
| FY2026-27 Q1 | [14](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | 12 | 7 | 3 | 4.7 | 7 |
| **FY2026-27 Q2** | [**8**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22Help%20desk%22%2C%22Client%20to%20dev%20lead%22%2C%22Prod%20monitoring%22%2C%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [6](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | 14 | 7 | 7 | 1.1 | 8 |

Peak: **18** in FY2025-26 Q3.

### Who found them since FY2025-26 Q1

```mermaid
%%{init: {"themeVariables": {"pie1": "#2a78d6", "pie2": "#eb6834", "pie3": "#1baf7a", "pie4": "#eda100", "pie5": "#e87ba4", "pie6": "#008300", "pieStrokeColor": "#ffffff", "pieOuterStrokeWidth": "0px", "pieOpacity": "1"}, "pie": {"textPosition": 0.8}}}%%
pie showData title Who found them since FY2025-26 Q1
    "Help desk" : 38
    "Client to dev lead" : 9
    "Prod monitoring" : 15
    "HackerOne" : 13
    "Smoke testing" : 11
    "Accessibility audit" : 2
```

| Found by | Bugs | Median days to fix |
|----------|-----:|------:|
| Help desk | [38](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | 3.5 |
| Client to dev lead | [9](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Client%20to%20dev%20lead%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | 8 |
| Prod monitoring | [15](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | 8.5 |
| HackerOne | [13](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | 1 |
| Smoke testing | [11](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | 6.5 |
| Accessibility audit | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Accessibility%20audit%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | 255 |
| **Total** | [**88**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | |

### Bug type since FY2025-26 Q1

```mermaid
%%{init: {"themeVariables": {"pie1": "#2a78d6", "pie2": "#eb6834", "pie3": "#1baf7a", "pie4": "#eda100", "pie5": "#e87ba4", "pie6": "#4a3aa7", "pie7": "#9085e9", "pieStrokeColor": "#ffffff", "pieOuterStrokeWidth": "0px", "pieOpacity": "1"}, "pie": {"textPosition": 0.8}}}%%
pie showData title Bug type since FY2025-26 Q1
    "Functional failure" : 49
    "Performance" : 6
    "Noisy logs" : 5
    "Sign-in and availability" : 5
    "Security" : 17
    "UI polish" : 4
    "Accessibility" : 2
```

| Found by | Functional failure | Performance | Noisy logs | Sign-in and availability | Security | Config | UI polish | Accessibility | Total |
|----------|------:|------:|------:|------:|------:|------:|------:|------:|------:|
| Help desk | [33](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%20bug-type%3A%22Functional%20failure%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%20bug-type%3A%22Performance%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | – | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%20bug-type%3A%22Security%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%20bug-type%3A%22UI%20polish%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | [38](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Help%20desk%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) |
| Client to dev lead | [4](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Client%20to%20dev%20lead%22%20bug-type%3A%22Functional%20failure%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [3](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Client%20to%20dev%20lead%22%20bug-type%3A%22Performance%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Client%20to%20dev%20lead%22%20bug-type%3A%22Sign-in%20and%20availability%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | – | – | – | [9](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Client%20to%20dev%20lead%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) |
| Prod monitoring | [5](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Functional%20failure%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Performance%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [5](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Noisy%20logs%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [3](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Sign-in%20and%20availability%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Security%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | – | – | [15](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) |
| HackerOne | – | – | – | – | [13](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Security%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | – | – | [13](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) |
| Smoke testing | [7](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22Performance%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | – | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22Security%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22UI%20polish%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | [11](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) |
| Accessibility audit | – | – | – | – | – | – | – | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Accessibility%20audit%22%20bug-type%3A%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20found-by%3A%22Accessibility%20audit%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) |
| **Total** | [**49**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20bug-type%3A%22Functional%20failure%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [**6**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20bug-type%3A%22Performance%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [**5**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20bug-type%3A%22Noisy%20logs%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [**5**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20bug-type%3A%22Sign-in%20and%20availability%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [**17**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20bug-type%3A%22Security%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | – | [**4**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20bug-type%3A%22UI%20polish%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [**2**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20bug-type%3A%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [**88**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2025-04-01..2026-09-30%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) |

---

## 🗓️ FY2026-27 Q2 at a glance

### Who found them in FY2026-27 Q2

```mermaid
%%{init: {"themeVariables": {"pie1": "#eb6834", "pie2": "#1baf7a", "pie3": "#eda100", "pie4": "#e87ba4", "pieStrokeColor": "#ffffff", "pieOuterStrokeWidth": "0px", "pieOpacity": "1"}, "pie": {"textPosition": 0.8}}}%%
pie showData title Who found them in FY2026-27 Q2
    "Client to dev lead" : 4
    "Prod monitoring" : 3
    "HackerOne" : 6
    "Smoke testing" : 1
```

| Found by | FY2026-27 Q2 | FY2026-27 Q1 |
|----------|------:|------:|
| Help desk | – | [4](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20found-by%3A%22Help%20desk%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) |
| Client to dev lead | [4](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22Client%20to%20dev%20lead%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [2](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20found-by%3A%22Client%20to%20dev%20lead%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) |
| Prod monitoring | [3](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [5](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20found-by%3A%22Prod%20monitoring%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) |
| HackerOne | [6](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20found-by%3A%22HackerOne%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) |
| Smoke testing | [1](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [3](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20found-by%3A%22Smoke%20testing%22%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) |
| Accessibility audit | – | – |
| **Total** | [**14**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-07-01..2026-09-30%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) | [**15**](https://github.com/orgs/GCTC-NTGC/projects/8/views/49?filterQuery=found-in%3AProd%20created%3A2026-04-01..2026-06-30%20bug-type%3A%22Functional%20failure%22%2C%22Performance%22%2C%22Noisy%20logs%22%2C%22Sign-in%20and%20availability%22%2C%22Security%22%2C%22Config%22%2C%22UI%20polish%22%2C%22Accessibility%22%20-reason%3A%22not%20planned%22%20-reason%3Aduplicate) |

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
| [#18007](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18007) | Smoke testing | UI polish | Open | `PreviewList` component styling is context specific |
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
- [#18007](https://github.com/GCTC-NTGC/gc-digital-talent/issues/18007) · Smoke testing · `PreviewList` component styling is context specific · open since 2026-09-14

---

## 📋 Notes

- **Found by:** Help desk (issue has the `help desk` label, or was opened by help desk staff), Client to dev lead, Prod monitoring (prod logs or Azure Monitor), HackerOne, Smoke testing (a team member testing in prod), Accessibility audit (only findings that mention prod; audit findings in UAT have Found in = UAT).
- **Found in:** Prod, UAT or Local. Only Prod is counted here; UAT and Local issues are tracked on the board.
- **Bug type:** set by reading each issue. Feature requests are left out. HackerOne findings show without details.
- **How prod bugs were found for this report:** the `help desk` label, "Prod" in the title, HackerOne and `security` issues, issues opened by the help desk, and a keyword search of every Bug for prod, production, talent.canada.ca, Azure, client and "reported by". A bug only counts once **Found by** is set on the board.
- Left out of every count: archived board items, issues closed as not planned or as a duplicate, UAT and local issues, and feature requests.
- **Per release** divides by full releases (vX.Y.0). **Patch releases** (vX.Y.Z) are bug-fix releases, counted separately as a sign of how urgent the fixes were.
- Quarters are Government of Canada fiscal quarters (fiscal year starts April 1).
