import pandas as pd
from Featuring_enginnering import GlobalData

GlobalData["Segment"] = "Other"

# High Risk
GlobalData.loc[(GlobalData["child_mort"] > 80) & (GlobalData["income"] < 5000), "Segment"] = "High Risk Country"

# Developed Nation
GlobalData.loc[(GlobalData["income"] > 30000) & (GlobalData["life_expec"] > 78), "Segment"] = "Developed Nation"

# Emerging Economy
GlobalData.loc[(GlobalData["income"].between(8000, 30000)), "Segment"] = "Emerging Economy"

# High Inflation Risk
GlobalData.loc[GlobalData["inflation"] > 15, "Segment"] = "High Inflation Risk"

# Health Critical
GlobalData.loc[(GlobalData["health"] < 5) & (GlobalData["child_mort"] > 70), "Segment"] = "Health Critical"

# Low GDP Trap
GlobalData.loc[GlobalData["gdpp"] < 2000, "Segment"] = "Low GDP Trap"

print(GlobalData.shape)
print(GlobalData.columns)
print(GlobalData.head())