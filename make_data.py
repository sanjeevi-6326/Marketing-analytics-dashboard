"""Makes SAMPLE marketing data (90 days, 6 channels, 13 campaigns). All numbers are made up."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(21)
# channel: (campaign list, daily spend per campaign in Rs, cost per click, click-through rate, lead rate)
setup = {
    "Google Search": (["Brand", "Generic", "Competitor"], 2600, 14, .060, .075),
    "Meta Ads":      (["Lead Form", "Retargeting"],       3200,  6, .012, .035),
    "Instagram":     (["Reels Promo", "Stories"],         2200,  7, .010, .028),
    "YouTube":       (["Explainer", "Shorts"],            1800,  4, .006, .016),
    "Email":         (["Newsletter", "Abandoned Lead"],    300,  1, .040, .120),
    "LinkedIn Ads":  (["Sponsored Content", "Message Ads"], 2800, 55, .008, .060),
}
days = pd.date_range("2026-09-16", periods=90)
rows = []
for ch, (camps, spend0, cpc, ctr, cvr) in setup.items():
    for ci, camp in enumerate(camps):
        for i, d in enumerate(days):
            wk = 1.15 if d.weekday() < 5 else .8                 # weekdays get more budget
            spend = spend0 * (1.15 - .3 * ci) * wk * rng.uniform(.85, 1.15)
            clicks = spend / (cpc * rng.uniform(.85, 1.15))
            imp = clicks / (ctr * rng.uniform(.9, 1.1))
            rate = cvr * (1.0 - .25 * ci) * rng.uniform(.8, 1.2)
            if camp == "Stories" and i >= 60:                    # planted: ad fatigue in the last 30 days
                rate *= 1 - .55 * (i - 60) / 29
            rows.append(dict(date=d.strftime("%Y-%m-%d"), channel=ch, campaign=camp, spend=round(spend),
                             impressions=int(imp), clicks=int(clicks), leads=int(rng.poisson(clicks * rate))))
df = pd.DataFrame(rows)
df.to_csv("marketing_sample.csv", index=False)

def kpi(x):
    s = x.sum(numeric_only=True)
    return pd.Series(dict(spend=s.spend, clicks=s.clicks, leads=s.leads, cpl=s.spend / s.leads,
                          ctr=s.clicks / s.impressions, cvr=s.leads / s.clicks))
last = df[df.date > "2026-11-14"]; prev = df[(df.date > "2026-10-15") & (df.date <= "2026-11-14")]
print(f"{len(df)} rows. Total spend Rs {df.spend.sum():,}, leads {df.leads.sum():,}, CPL Rs {df.spend.sum()/df.leads.sum():.0f}")
t = df.groupby("channel").apply(kpi).round(3)
t["spend_share"] = (t.spend / t.spend.sum()).round(3); t["lead_share"] = (t.leads / t.leads.sum()).round(3)
print(t.sort_values("cpl").to_string())
a, b = last.groupby("campaign").apply(kpi).cpl, prev.groupby("campaign").apply(kpi).cpl
print("\nCPL change, last 30 vs previous 30 days (campaigns):")
print(((a / b - 1) * 100).round(0).sort_values(ascending=False).head(4).to_string())
print(f"\nLast 30 vs previous 30: spend {last.spend.sum()/prev.spend.sum()-1:+.1%}, leads {last.leads.sum()/prev.leads.sum()-1:+.1%}")
