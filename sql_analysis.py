import duckdb

con = duckdb.connect("bank_fraud.duckdb")

print("\n=== FRAUD OVERVIEW ===\n")

query = """
SELECT
    COUNT(*) AS total_transactions,
    SUM(is_fraud) AS fraud_transactions,
    ROUND(
        SUM(is_fraud) * 100.0 / COUNT(*),
        2
    ) AS fraud_rate_pct
FROM bank_fraud;
"""

result = con.execute(query).fetchdf()

print(result)


print("\n=== FRAUD BY ACCOUNT TYPE ===\n")

print(con.execute("""
SELECT
    account_type,
    COUNT(*) AS transactions,
    SUM(is_fraud) AS fraud_count
FROM bank_fraud
GROUP BY account_type;
""").fetchdf())


print("\n=== STATE AND CITY FRAUD ANALYSIS ===\n")

print(con.execute("""
SELECT
    State,
    COUNT(*) AS transactions,
    SUM(Is_Fraud) AS fraud_count,
    ROUND(
        SUM(Is_Fraud) * 100.0 / COUNT(*),
        2
    ) AS fraud_rate_pct
FROM bank_fraud
GROUP BY State
ORDER BY fraud_rate_pct DESC;               
""").fetchdf()) 

print(con.execute("""
SELECT
    City,
    COUNT(*) AS transactions,
    SUM(Is_Fraud) AS fraud_count,
    ROUND(
        SUM(Is_Fraud) * 100.0 / COUNT(*),
        2
    ) AS fraud_rate_pct
FROM bank_fraud
GROUP BY City
ORDER BY fraud_rate_pct DESC
LIMIT 20;
""").fetchdf())  


print(con.execute("""
SELECT *
FROM bank_fraud
LIMIT 1;
""").fetchdf()) 

print("\n=== FRAUD ON WEEKDAYS/WEEKENDS ===\n")
print(con.execute("""
SELECT
    Weekend_Flag,
    COUNT(*) AS transactions,
    SUM(Is_Fraud) AS fraud_count,
    ROUND(
        SUM(Is_Fraud) * 100.0 / COUNT(*),
        2
    ) AS fraud_rate_pct
FROM bank_fraud
GROUP BY Weekend_Flag;
    
""").fetchdf()) 

print("\n=== TIMELINE OF WHEN FRUAD TOOK PLACE ===\n")
print(con.execute("""
SELECT
    Time_Bucket,
    COUNT(*) AS transactions,
    SUM(Is_Fraud) AS fraud_count,
    ROUND(
        SUM(Is_Fraud) * 100.0 / COUNT(*),
        2
    ) AS fraud_rate_pct
FROM bank_fraud
GROUP BY Time_Bucket;
    
""").fetchdf()) 


print("\n=== Device Risk Analysis ===\n")
print(con.execute("""
SELECT
    Device_Type,
    COUNT(*) AS transactions,
    SUM(Is_Fraud) AS fraud_count,
    ROUND(
        SUM(Is_Fraud)*100.0/COUNT(*),
        2
    ) AS fraud_rate_pct
FROM bank_fraud
GROUP BY Device_Type
ORDER BY fraud_rate_pct DESC;
""").fetchdf())


print("\n=== Merchant Category Analysis ===\n")
print(con.execute("""
SELECT
    Merchant_Category,
    COUNT(*) AS transactions,
    SUM(Is_Fraud) AS fraud_count,
    ROUND(
        SUM(Is_Fraud)*100.0/COUNT(*),
        2
    ) AS fraud_rate_pct
FROM bank_fraud
GROUP BY Merchant_Category
ORDER BY fraud_rate_pct DESC;
""").fetchdf()) 

print("\n=== Fraud loss exposure ===\n")
print(con.execute("""
SELECT
SUM(Transaction_Amount) AS total_amount,

SUM(
CASE
WHEN Is_Fraud = 1
THEN Transaction_Amount
ELSE 0
END
) AS fraud_amount
FROM bank_fraud;
""").fetchdf())     

print("\n===Fraud Amount by Transaction Type ===\n")
print(con.execute("""
SELECT
Transaction_Type,

SUM(
CASE
WHEN Is_Fraud = 1
THEN Transaction_Amount
ELSE 0
END
) AS fraud_loss

FROM bank_fraud

GROUP BY Transaction_Type

ORDER BY fraud_loss DESC;
""").fetchdf())     

print("\n===Transaction Size Category Analysis===\n")
print(con.execute("""
SELECT
"Transaction Size Category",

COUNT(*) AS transactions,

SUM(Is_Fraud) AS fraud_count,

ROUND(
SUM(Is_Fraud)*100.0/COUNT(*),
2
) AS fraud_rate_pct

FROM bank_fraud

GROUP BY "Transaction Size Category"

ORDER BY fraud_rate_pct DESC;
""").fetchdf()) 

print("\n===Top Fraudulent Transactions===\n")
print(con.execute("""
SELECT
Customer_Name,
Transaction_Amount,
Transaction_Type,
City,
State

FROM bank_fraud

WHERE Is_Fraud = 1

ORDER BY Transaction_Amount DESC

LIMIT 20;
""").fetchdf()) 

print("\n===Average Fraud Amount vs Normal Amount ===\n")
print(con.execute("""
SELECT
    Is_Fraud,
    ROUND(AVG(Transaction_Amount),2) AS avg_amount
FROM bank_fraud
GROUP BY Is_Fraud;
""").fetchdf())

print("\n=== Top 10 High-Risk States by Fraud Rate ===\n")
print(con.execute("""
SELECT
    State,
    COUNT(*) AS transactions,
    SUM(Is_Fraud) AS fraud_count,
    ROUND(
        SUM(Is_Fraud)*100.0/COUNT(*),
        2
    ) AS fraud_rate_pct
FROM bank_fraud
GROUP BY State
HAVING COUNT(*) > 1000
ORDER BY fraud_rate_pct DESC
LIMIT 10;
""").fetchdf())                  
