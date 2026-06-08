import duckdb

con = duckdb.connect("bank_fraud.duckdb")

con.execute("""
CREATE OR REPLACE TABLE bank_fraud AS
SELECT *
FROM read_csv_auto(
    'C:\Data\Bank_Transaction_Fraud_Detection.csv',
    ignore_errors=true
)
""")

print(con.execute("SELECT COUNT(*) FROM bank_fraud").fetchall())

print("Dataset loaded successfully!")

print(con.execute("DESCRIBE bank_fraud").fetchdf())

print(con.execute("""
SELECT COUNT(*)
FROM bank_fraud
""").fetchall())

print(con.execute("""
SELECT COUNT(DISTINCT customer_id) AS total_customers
FROM bank_fraud
""").fetchall())

print(con.execute("""
DESCRIBE bank_fraud
""").fetchdf())