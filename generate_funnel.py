import random
import pandas as pd
from faker import Faker
from datetime import date, timedelta

fake = Faker()
fake.seed_instance(42)   # same "random" data every run
random.seed(42)

# --- campaigns: 10 email, 5 DM ---
creative_themes = [
    "Spring Rate Offer", "Balance Transfer", "Seasonal Push",
    "Payment Reminder", "New Card Offer", "Refinance Offer",
]
campaigns = []
for i in range(1, 11):
    campaigns.append({"campaign_id": f"EML-{i:02d}", "channel": "Email",
                      "creative_name": creative_themes[i % len(creative_themes)]})
for i in range(1, 6):
    campaigns.append({"campaign_id": f"DM-{i:02d}", "channel": "Direct Mail",
                      "creative_name": creative_themes[i % len(creative_themes)]})

customer_types = ["PC", "FC", "NC"]   # Present / Former / Applicants

# audience size per segment — PC is the biggest group
audience_range = {"PC": (10000, 20000), "FC": (5000, 12000), "NC": (2000, 6000)}

start_date = date(2026, 6, 1)
rows = []

for c in campaigns:
    # email: weekly send; DM: every 2 weeks — for 180 days
    step = 7 if c["channel"] == "Email" else 14
    send_date = start_date
    while send_date < start_date + timedelta(days=180):
        for cust in customer_types:
            lo, hi = audience_range[cust]
            audience = fake.random_int(min=lo, max=hi)
            delivered = int(audience * 0.95) if c["channel"] == "Email" else int(audience * 0.98)

            # ---- TODO: funnel maths (your part) ----
            # Email opens: 20-30% of delivered (PC highest, NC lowest)
            # Email clicks: 2-5% of delivered
            # Email applications: 5-10% of clicks
            # DM applications: 0.5-2% of delivered (no opens/clicks for DM)
            # Loans booked: 20-40% of applications (PC highest)
            # Spend: DM ~$0.80 per delivered piece; Email ~$0.01
            if c["channel"] == "Email" :
                if cust == "NC" :
                            opens = int(delivered * 0.2)
                elif cust == "FC" :
                            opens =  int(delivered * 0.26)
                else:
                            opens = int(delivered * 0.36)
            else:
                   opens = None

            if c["channel"] == "Email" :
             if cust == "NC" :
                    clicks = int(delivered * 0.05)
             elif cust == "FC" :
                    clicks = int(delivered * 0.08)
             else :
                    clicks = int(delivered * 0.1)
            else:
             clicks = None

            if c["channel"] == "Direct Mail" :
                  if cust == "NC" :
                        applications = int(delivered * 0.01)
                  elif cust == "FC" :
                        applications = int(delivered * 0.015)
                  else:
                        applications = int(delivered * 0.025)
            elif c["channel"] == "Email" :
                  if cust == "NC" :
                        applications = int(clicks * 0.05)
                  elif cust == "FC" :
                        applications = int(clicks * 0.08)
                  else:
                        applications = int(clicks * 0.1)
            else:
                  applications = None                
                  
            if cust == "PC" :
                  loans_booked = int(applications * 0.4)
            elif cust == "FC":
                  loans_booked = int(applications * 0.25)
            else:
                  loans_booked = int(applications * 0.1)

            if c["channel"] == "Direct Mail" :
                  spend = int(delivered * 0.8)
            else:
                  spend = int(delivered * 0.01)
            

            rows.append({
                "campaign_id": c["campaign_id"],
                "channel": c["channel"],
                "creative_name": c["creative_name"],
                "customer_type": cust,
                "send_date": send_date,
                "audience": audience,
                "delivered": delivered,
                "opens": opens,
                "clicks": clicks,
                "applications": applications,
                "loans_booked": loans_booked,
                "spend": spend,
            })
        send_date += timedelta(days=step)

df = pd.DataFrame(rows)
df.to_csv("funnel_daily.csv", index=False)
print(df.head())
print("rows:", len(df))

import pandas as pd
df = pd.read_csv('funnel_daily.csv')
print(len(df))
print(df[df['applications'] == 0].groupby('channel').size())
