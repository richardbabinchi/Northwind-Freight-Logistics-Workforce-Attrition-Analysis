# Northwind Freight Logistics | Workforce attrition in Power BI

Northwind ended December 2024 with 438 employees, down from 447 in November. Nine people left during December and nobody joined. I built a two-page Power BI report to answer the questions behind that change: was the workforce already shrinking, and what could HR learn from the people who left?

**Project:** 10Alytics workforce analytics case study  
**Tools:** Power BI Desktop and DAX  
**Data:** 2,503 employee lifecycle events covering 900 employees across four Nigerian branches, 2019–2024

## The report

| Page | What a manager can explore |
|---|---|
| Workforce Overview | Compare headcount, hires and exits with the previous month, follow the monthly headcount trend, and compare departures across departments and genders. |
| Attrition Deep Dive | Examine when people left, how long they stayed, whether departures were voluntary, and how exit counts varied by age and gender. Review individual exit reasons alongside performance ratings. |

## What the data showed

**Headcount was already falling before December.** It went from 452 in October to 447 in November and 438 in December. Exits rose from five in November to nine in December. With no December hires, those nine exits account for the entire monthly decline.

**One in four exits was a high performer leaving voluntarily.** Across the full period, 121 leavers were rated *Exceeds Expectations*. Five of those exits were involuntary. Applying both the performance and exit-type criteria gave 116 regretted exits out of 462 departures (25.11%). HR could start by reviewing the recorded reasons for those 116 departures. The brief supplies no approved threshold for judging whether that share is acceptable.

**February recorded the most departures across the six years.** February accounted for 56 exits and March for 54. Before changing staffing plans around those months, I would check the breakdown by year to see how consistently the pattern occurred.

## How I checked the figures

The source records hires, reviews, promotions, transfers and exits. One employee can appear several times. For exit measures, I counted exit events so a performance review could never be counted as a departure. I calculated age at the date of departure and used that age to group leavers.

| Check | Result |
|---|---:|
| December closing headcount | 447 opening + 0 hires − 9 exits = **438** |
| December change in monthly exits | 9 in December − 5 in November = **+4** |
| Share of all employees hired who had left by the end of 2024 | 462 ÷ 900 = **51.33%** |
| Voluntary share of all exits | 439 ÷ 462 = **95.02%** |

The 51.33% figure covers the entire 2019–2024 hiring history. Monthly turnover answers a different question and requires a workforce denominator for that month. The age chart likewise shows the number of departures in each group. Comparing the likelihood of leaving would also require the size of each age group in the workforce.

## What remains open

The referral card shows the share of referral hires still employed at the end of the dataset. Whether referral hires stay longer than other hires remains an open question because the groups can have different lengths of follow-up.
