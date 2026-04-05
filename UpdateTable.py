from Country_Segmentation import GlobalData
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Shruti@12",
    database="GlobalDevelopmentD"
)

cursor = connection.cursor()

# lowercase columns
GlobalData.columns = GlobalData.columns.str.lower()

for _, row in GlobalData.iterrows():
    cursor.execute("""
    INSERT INTO country_stats (
        country, child_mort, exports, health, imports, income,
        inflation, life_expec, total_fer, gdpp,
        development_index, trade_balance, health_impact_ratio, risk_flag, segment
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    ON DUPLICATE KEY UPDATE
        child_mort=VALUES(child_mort),
        exports=VALUES(exports),
        health=VALUES(health),
        imports=VALUES(imports),
        income=VALUES(income),
        inflation=VALUES(inflation),
        life_expec=VALUES(life_expec),
        total_fer=VALUES(total_fer),
        gdpp=VALUES(gdpp),
        development_index=VALUES(development_index),
        trade_balance=VALUES(trade_balance),
        health_impact_ratio=VALUES(health_impact_ratio),
        risk_flag=VALUES(risk_flag),
        segment=VALUES(segment)
    """, (
        row["country"],
        row["child_mort"],
        row["exports"],
        row["health"],
        row["imports"],
        row["income"],
        row["inflation"],
        row["life_expec"],
        row["total_fer"],
        row["gdpp"],
        row["development_index"],
        row["trade_balance"],
        row["health_impact_ratio"],
        row["risk_flag"],
        row["segment"]
    ))

connection.commit()
connection.close()

print("Data inserted/updated successfully!")