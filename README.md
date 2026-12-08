# Beyond Headcount: Investigating Workforce Attrition at Northwind

Northwind hired **68 people** in 2024, yet ended the year with **40 fewer employees**. I built a two-page Power BI report to show management where staffing capacity had fallen and give HR a starting point for investigating high-performer departures.

## Project at a glance

| Business question | Answer |
|---|---|
| Did hiring keep pace in 2024? | **68 hires and 108 exits.** Headcount fell from 478 to 438, an **8.4% decline**. |
| What happened in December? | **Nine exits and zero hires.** Headcount fell from 447 to 438 in one month. |
| Where should HR start its retention review? | Across **2019–2024**, **116 of 462 exits** were voluntary departures by high performers. **29 of those 116** cited a better offer. |

**Tools:** Power BI Desktop, DAX and Python for independent checks.  
**Scope:** 900 employees, 2,503 employment events, five departments and four Nigerian branches. Source: 10Alytics workforce analytics case study.

[Executive dashboard](#executive-dashboard) · [Key findings](#key-findings) · [Data model and validation](#data-model-and-validation) · [Selected DAX measures](#selected-dax-measures) · [Recommendations](#business-recommendations) · [Project files](#project-files)

## Executive dashboard

[![Northwind Workforce Overview showing 438 employees at year end, 68 hires, 108 exits and the 2024 headcount trend](assets/workforce-overview.png)](assets/workforce-overview.png?raw=true)

*Workforce Overview, 2024. Headcount is a month-end snapshot. Hires and exits are totals for the selected period.*

## Business problem

Managers in Lagos, Abuja, Port Harcourt and Kano needed to decide whether departures were creating gaps in staffing. An exit count alone could not answer that question: the same number of departures has different consequences when replacement hiring keeps pace. HR also needed to distinguish voluntary high-performer exits from retirements, restructuring and other departures before choosing a response.

## Key findings

### 1. Hiring stopped as departures continued

Headcount closed October at **452**, November at **447** and December at **438**. No one joined in November or December. Five people left in November and nine in December. These two months accounted for **14 of the annual net loss of 40**. The operational question is which of those reductions affected planned route or shift coverage.

### 2. A better offer was the most common recorded reason among departing high performers

I identified **121 leavers** rated *Exceeds Expectations* at exit. Five left involuntarily. Applying the voluntary-exit rule reduced the count to **116**, or **25.11% of all 462 departures**. Within this group, 29 cited a better offer, 24 retirement, 22 relocation, 21 personal reasons and 20 a career change. The 29 better-offer cases give HR a specific group to investigate. The records do not establish whether pay drove those decisions.

[![Attrition Deep Dive showing the share of regretted exits, tenure at exit, voluntary exits, exits by calendar month and hiring channels](assets/attrition-deep-dive.png)](assets/attrition-deep-dive.png?raw=true)

*Attrition Deep Dive, full 2019–2024 case history. “Regretted” means a voluntary departure by an employee rated Exceeds Expectations at exit.*

### 3. February and March warrant a closer look before changing hiring plans

February recorded **56 exits** and March **54** across the case history. Those are pooled counts. Comparing individual years and branch sizes would help establish whether the pattern recurs frequently enough to plan recruitment around it.

## Data model and validation

The central event table records hires, exits, transfers, promotions and performance reviews. An employee can appear several times. I used the event type to distinguish workforce movements from other records. Employee, department and location dimensions provide the reporting breakdowns. The calendar dimension supports monthly comparisons.

| Check | Reconciliation |
|---|---|
| Full case history | 900 employees hired − 462 departures = **438 employees remaining** |
| 2024 headcount | 478 opening + 68 hires − 108 exits = **438 closing** |
| December headcount | 447 opening + 0 hires − 9 exits = **438 closing** |
| December change in exits | 9 exits − 5 in November = **4 more departures** |

**Reading the percentages.** The overview displays 12.00% for 2024, equivalent to 108 exits divided by 900 historical hires. The 8.4% headline uses opening headcount and measures the change in workforce size. Calculating an annual turnover rate would require a stated average-headcount denominator. The referral KPI describes the share still employed at the reporting cut-off. A fair comparison of retention across hiring channels would require comparable follow-up periods.

## Selected DAX measures

The choice of exit record matters here. Using a performance review from another date could classify someone differently from their rating when they left.

```dax
Regretted Exits =
CALCULATE(
    COUNTROWS('Fact_table'),
    'Fact_table'[EventType] = "Exit",
    'Fact_table'[ExitType] = "Voluntary",
    'Fact_table'[PerformanceRating] = "Exceeds Expectations"
)
```

```dax
Regretted Share of Exits =
DIVIDE([Regretted Exits], [Total Exits])
```

The second measure answers *“What share of all departures were voluntary high-performer exits?”* Measuring the chance that a high performer will leave would require the number of high performers employed during the period.

## Business recommendations

| Owner | Recommended action | What to check next |
|---|---|---|
| Operations managers | Compare the 40-person net reduction with budgeted roles and shift requirements by branch. | Which reductions were planned, and where is cover still needed? |
| HR business partners | Review exit feedback for the 29 high performers who cited better offers. | Are particular roles or pay bands recurring, and what did employees say about the competing offer? |
| Workforce planning | Reconcile opening headcount, hires, exits and closing headcount in each monthly review. | Flag months where departures exceed hiring and track whether the gap persists. |

## Project files

- [Workforce Overview dashboard excerpt](assets/workforce-overview.png)
- [Attrition Deep Dive dashboard excerpt](assets/attrition-deep-dive.png)
- [Python checks for the headline figures](analysis/verify.py) — run with the original 10Alytics HR events CSV.

## Project conclusion

The staffing figures explain how Northwind reached 438 employees. Deciding which roles to refill requires branch-level operating plans. For retention, the most actionable result was narrowing 462 departures to 29 high performers who cited better offers. This gives HR a manageable first review before committing to a broader intervention.
