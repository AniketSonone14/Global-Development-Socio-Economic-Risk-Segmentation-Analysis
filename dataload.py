import pandas as pd 

GlobalData = pd.read_csv("Country_data - Sheet1.csv")

def cap_outliers(GlobalData, col):
    Q1 = GlobalData[col].quantile(0.25)
    Q3 = GlobalData[col].quantile(0.75)
    IQR = Q3 - Q1
    
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    
    GlobalData[col] = GlobalData[col].clip(lower, upper)

median_inf = GlobalData["inflation"].median()
GlobalData.loc[GlobalData["inflation"] < 0, "inflation"] = median_inf

print (GlobalData.head())
print(GlobalData.isnull().sum())
print(GlobalData.duplicated().sum())