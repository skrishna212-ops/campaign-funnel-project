# Campaign Funnel Project

A synthetic campaign-performance dataset, built end to end: data generation with Python + Faker, analysis with pandas, and a Tableau dashboard.

## What this is

Fifteen fictional campaigns (10 email, 5 direct mail) sent to three customer types — Present Customers (PC), Former Customers (FC), and Applicants (NC) — over 180 days (June–November 2026). Every number is synthetic, generated with Faker. No real customer data is used anywhere.

- **Email funnel:** delivered → opens → clicks → applications → loans booked
- **Direct mail funnel:** delivered → applications → loans booked (physical mail has no opens or clicks)

## Files

- `generate_funnel.py` — generates the dataset with Faker (seed 42) and writes `funnel_daily.csv`
- `analyze_funnel.py` — pandas analysis: totals and rates by channel and customer type
- `funnel_daily.csv` — 975 rows, one per campaign send × customer type

## The dataset

| | |
|---|---|
| Rows | 975 |
| Campaigns | 15 (10 email, 5 direct mail) |
| Customer types | PC, FC, NC |
| Creative themes | 6, cycled across sends |
| Period | 180 days, June–November 2026 |
| Total delivered | 8,608,044 |
| Total opens | 2,078,991 |
| Total clicks | 587,982 |
| Total applications | 88,138 |
| Total loans booked | 30,114 |
| Total spend | $1,516,090 |

## Findings

- **Email is far cheaper per booked loan than direct mail: $3.75 vs $119.98.** Overall cost per loan is $50.35.
- **Present customers convert best, applicants worst.** Booked rate (loans ÷ applications): PC ~40% on both channels, FC ~24–25%, NC 5.2% on email and 8.9% on direct mail.
- **Email open rates:** PC 36%, FC 26%, NC 20%. Click-through (clicks ÷ delivered): PC 10%, FC 8%, NC 5%.
- **Cost per booked loan by segment:** PC email $2.52, FC email $6.46, NC email $80.18, PC direct mail $80.34, FC direct mail $216.83, NC direct mail $912.50.
- **Creative theme made no difference** — all six themes booked at 34–35% with a cost of $3.62–$3.80 per loan on email, because the generator applies the same rates to every theme.
- **Rates are flat across months** — the generator uses the same rate every send, so monthly volumes vary (audience sizes differ per send) while rates hold steady.

Rates are computed on totals (sum first, then divide), not by averaging row-level ratios.

## Dashboard

[View the dashboard on Tableau Public](https://public.tableau.com/app/profile/venkata.siripurapu/viz/CampaignPerformance_17960887132680/CampaignPerformance)

KPI tiles, email and direct-mail funnels, loans and cost by channel, and monthly volumes by channel and customer type.

## How to run it

```bash
pip install pandas Faker
python generate_funnel.py   # writes funnel_daily.csv
python analyze_funnel.py    # prints totals and rates
```

Python 3.15, pandas, and Faker. No sign-in or account needed — everything runs locally.
