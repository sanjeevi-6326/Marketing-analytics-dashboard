"""Embeds marketing_sample.csv into template.html and writes dashboard.html (works offline, no libraries)."""
import json
import pandas as pd
df = pd.read_csv("marketing_sample.csv")
rows = [dict(d=r.date, ch=r.channel, camp=r.campaign, spend=int(r.spend), imp=int(r.impressions), clk=int(r.clicks), leads=int(r.leads))
        for r in df.itertuples()]
html = open("template.html").read().replace("/*DATA*/", json.dumps(rows, separators=(",", ":")))
open("dashboard.html", "w").write(html)
print("dashboard.html written,", len(html) // 1024, "KB")
