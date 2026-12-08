# Northwind Freight Logistics | Why did headcount fall in 2024?

**Power BI · DAX · Workforce analytics**  
*10Alytics case study · 900 employees · Four Nigerian branches · 2019–2024*

**Northwind closed 2024 with 40 fewer employees.** It hired 68 people and lost 108, taking headcount from 478 to 438. December accounted for nine of those 40 net losses. Across the full six-year record, one in four departures was a high performer leaving voluntarily.

| Management question | Finding | Decision it supports |
|---|---|---|
| Did hiring keep pace in 2024? | 68 hires against 108 exits. December alone had nine exits and zero hires. | Check which of the 40 net positions operations needs to refill. |
| Where should HR start its retention review? | 116 of 462 departures were voluntary exits by high performers. Of those 116, 29 cited a better offer. | Review the roles and pay bands behind those 29 cases before proposing a wider pay change. |

![Power BI Workforce Overview filtered to 2024, showing 438 closing headcount, 68 hires, 108 exits and the monthly headcount trend](assets/workforce-overview.png)

## Project overview

I built a two-page Power BI report for a logistics management team that needs to plan staffing across Lagos, Abuja, Port Harcourt and Kano. The underlying file contains 2,503 events, including hires, departures, reviews, promotions and transfers. I counted hire and exit events separately so a performance review could never count as another employee joining or leaving.

**Workforce Overview** tracks month-end headcount, hiring and departures. **Attrition Deep Dive** examines tenure at exit, performance, recorded exit reasons, salary bands, age groups and recruitment channels.

## Detailed analysis

### The annual staffing gap widened at year end

Headcount fell from **452 in October to 447 in November and 438 in December**. November recorded five exits. December recorded nine. Nobody joined in either month. Reconciling the monthly figures shows how the decline arose and gives managers a check on the headline count.

The overview screenshot uses the **2024 year filter**. Its 12.00% figure equals 108 exits divided by 900 historical hires. For annual workforce planning I use the reconciled counts above. A conventional annual turnover calculation would need an explicitly defined average workforce denominator.

### High-performing leavers had different reasons for leaving

The exit records identify **121** people rated *Exceeds Expectations*. Five left involuntarily. Applying both the performance and voluntary-exit criteria gives **116 regretted exits**, or **25.11% of all 462 departures**. A better offer was the most common recorded reason in this group (29), followed by retirement (24), relocation (22), personal reasons (21) and career change (20). Those categories point to different actions for HR.

![Power BI Attrition Deep Dive across all years, showing regretted exits, average tenure, voluntary exit share, monthly exits and recruitment channels](assets/attrition-deep-dive.png)

### February had the highest combined exit count

February recorded **56 exits** across the case history, followed by March with **54**. The small gap is a reason to break the figures down by year and branch before staffing around a presumed seasonal peak. The referral card likewise describes the proportion of referral hires still employed at the reporting cut-off. Comparing how long different hiring channels retain staff would require equivalent follow-up periods.

## Recommendations

1. **Operations:** Reconcile the net loss of 40 with budgeted positions and route or shift requirements by branch. This distinguishes planned reductions from roles that need cover.
2. **HR:** Start with the 29 high performers who cited a better offer. Compare their roles, pay bands and tenure, and use exit feedback to investigate what made the offers attractive.
3. **Workforce planning:** Pair hiring and exits in the monthly review. Report the opening headcount, hires, exits and closing headcount together so managers can see what changed.

## Conclusion

The clearest operational finding is the 2024 hiring shortfall. The clearest retention lead is a specific group of 29 employees whose exit records warrant follow-up. The first finding can inform staffing decisions now. The second gives HR a focused investigation before it commits to an intervention.

[Reproduce the headline figures with the supplied case-study CSV](analysis/verify.py). Source: 10Alytics, *Northwind Freight Logistics — Workforce Attrition & Retention Analysis*.
