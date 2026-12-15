# Marketing analytics dashboard

**Summary:** An interactive dashboard that tracks spend, clicks, leads and cost per lead (CPL) by channel, with drill-down to campaigns, on sample data.
**Finding:** Email makes 40% of leads for 2% of spend, while LinkedIn Ads takes 21% of spend for 3% of leads.

## Open it
Double-click `dashboard.html` (works offline, no installs). To rebuild from scratch:

    pip install pandas numpy
    python make_data.py          # makes marketing_sample.csv
    python build_dashboard.py    # writes dashboard.html

## What it does
- **Filters:** period (30, 45 or 90 days) and channel buttons.
- **Six KPI tiles:** spend, clicks, leads, cost per lead, click rate, lead rate, each compared with the previous period (green is better, red is worse; spend is neutral).
- **Two trend charts:** leads and cost per lead, 7-day rolling.
- **Drill-down:** click a channel row (or a channel button) to see only that channel's KPIs, trends and campaigns. Click the same row again to go back.
- **Sortable tables:** click any column heading.

## Data source (read this)
`marketing_sample.csv` is **made up** by `make_data.py`: 90 days (16 Sep to 14 Dec 2026), 6 channels, 13 campaigns, 1,170 rows, spend in Rs. One pattern was planted on purpose: the Instagram Stories campaign gets worse in the last 30 days (ad fatigue).

## Findings (sample data)
| Channel | Spend share | Lead share | Cost per lead |
|---|---|---|---|
| Email | 2.2% | 39.9% | Rs 9 |
| Meta Ads | 23.4% | 21.3% | Rs 188 |
| Google Search | 24.3% | 17.9% | Rs 233 |
| YouTube | 13.2% | 8.4% | Rs 268 |
| Instagram | 16.1% | 9.3% | Rs 296 |
| LinkedIn Ads | 20.8% | 3.1% | Rs 1,132 |

Overall: Rs 25.8 lakh spent, 15,086 leads, CPL Rs 171. Last 30 days vs the previous 30: spend -0.5%, leads -4.6%.
- Meta Ads has the most clicks but a low lead rate (3.2%), so cheap clicks are not cheap leads.
- Instagram Stories CPL rose 26% against the previous 30 days and sits at Rs 425 against Rs 263 for Reels Promo in the same channel.
- LinkedIn Message Ads CPL rose 35%.

## Recommendations
1. **Test moving 20% of the LinkedIn budget** to Google Search and Meta Lead Form for 4 weeks, and watch lead quality, not just count.
2. **Refresh Instagram Stories creative** now; pause it if CPL stays above Rs 400 after two weeks.
3. **Grow the email list** (lead magnets, website sign-ups). Email CPL looks tiny because it reaches people who already know the brand, so do not expect it to scale in a straight line.

## Limits
- Made-up data, so the findings show how the dashboard works, not what real campaigns do.
- Leads are counted equally. Real analysis needs lead quality, sales and revenue per channel.
- Attribution is simple (each lead belongs to one channel). Real customers touch several channels.
- Email "spend" is a rough cost per send.

## If I used AI tools, what I checked myself
AI helped write the code. Tick only what you really did:
- [ ] I opened the dashboard and tested every filter and the drill-down.
- [ ] I recalculated one CPL by hand (spend divided by leads) and matched the dashboard.
- [ ] I compared the dashboard's totals with `output.txt`.
- [ ] I understand why the first KPI row has no comparison for "All 90 days".

## What I would do differently next time
Connect real data (Google Ads and Meta exports), add lead quality and revenue, and add a budget target line to each chart.
