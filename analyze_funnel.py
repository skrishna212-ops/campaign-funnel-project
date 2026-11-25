import pandas as pd

df = pd.read_csv("funnel_daily.csv")

tot = df.groupby("channel")[["delivered", "opens", "clicks",
    "applications", "loans_booked", "spend"]].sum()

tot["ctr"] = tot["clicks"] / tot["delivered"]
tot["opr"] = tot["opens"] / tot["delivered"]
tot["app_rate"] = tot["applications"] / tot["delivered"]
tot["booked_rate"] = tot["loans_booked"] / tot["applications"]
tot["cost_per_loan"] = tot["spend"] / tot["loans_booked"]
print(tot)

tot_cust = df.groupby("customer_type")[["delivered", "opens", "clicks", "applications", "loans_booked", "spend"]].sum()

tot_cust["ctr"] = tot_cust["clicks"] / tot_cust["delivered"]
tot_cust["opr"] = tot_cust["opens"] / tot_cust["delivered"]
tot_cust["app_rate"] = tot_cust["applications"] / tot_cust["delivered"]
tot_cust["booked_rate"] = tot_cust["loans_booked"] / tot_cust["applications"]
tot_cust["cost_per_loan"] = tot_cust["spend"] / tot_cust["loans_booked"]
print(tot_cust)

tot_cust_ch = df.groupby(["customer_type", "channel"])[["delivered", "opens", "clicks", "applications", "loans_booked", "spend"]].sum()

tot_cust_ch["ctr"] = tot_cust_ch["clicks"] / tot_cust_ch["delivered"]
tot_cust_ch["opr"] = tot_cust_ch["opens"] / tot_cust_ch["delivered"]
tot_cust_ch["app_rate"] = tot_cust_ch["applications"] / tot_cust_ch["delivered"]
tot_cust_ch["booked_rate"] = tot_cust_ch["loans_booked"] / tot_cust_ch["applications"]
tot_cust_ch["cost_per_loan"] = tot_cust_ch["spend"] / tot_cust_ch["loans_booked"]
print(tot_cust_ch)