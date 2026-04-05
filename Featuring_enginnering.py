from dataload import GlobalData

GlobalData["Development_Index"] = (GlobalData["income"] + GlobalData["gdpp"] + GlobalData["life_expec"])/GlobalData["child_mort"]
GlobalData["Trade_Balance"] = GlobalData["exports"] - GlobalData["imports"]
GlobalData["Health_Impact_Ratio"] = GlobalData["health"]/GlobalData["child_mort"]
GlobalData["Risk_Flag"] = "Low"

GlobalData.loc[
    (GlobalData["income"] < GlobalData["income"].quantile(0.3)) &
    (GlobalData["gdpp"] < GlobalData["gdpp"].quantile(0.3)) &
    (GlobalData["child_mort"] > GlobalData["child_mort"].quantile(0.7)) &
    (GlobalData["inflation"] > GlobalData["inflation"].quantile(0.7)),
    "Risk_Flag"
] = "High"

print(GlobalData.head())
