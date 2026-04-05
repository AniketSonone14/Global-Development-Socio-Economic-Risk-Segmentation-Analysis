import mysql.connector

connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password= "Shruti@12",
    database = "GlobalDevelopmentD")
cursor = connection.cursor()
# create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS country_stats (
    country VARCHAR(100) PRIMARY KEY,
    child_mort FLOAT,
    exports FLOAT,
    health FLOAT,
    imports FLOAT,
    income INT,
    inflation FLOAT,
    life_expec FLOAT,
    total_fer FLOAT,
    gdpp INT,
    development_index FLOAT,
    trade_balance FLOAT,
    health_impact_ratio FLOAT,
    risk_flag VARCHAR(50),
    segment VARCHAR(250));
""")

print("Table created successfully!")

connection.commit()
connection.close()