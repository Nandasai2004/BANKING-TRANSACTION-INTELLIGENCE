
import mysql.connector

# R03: More Than 10 Transactions Per Day

DAILY_TRANSACTION_LIMIT = 10

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="banking_intelligence"
)

print("Connected to Banking Intelligence Database!")

cursor = connection.cursor()

query = """
SELECT
    account_id,
    transaction_date,
    COUNT(*) AS total_transactions
FROM transaction_logs
WHERE account_id IS NOT NULL
  AND transaction_date IS NOT NULL
GROUP BY account_id, transaction_date
HAVING COUNT(*) > 10
ORDER BY total_transactions DESC;
"""

cursor.execute(query)
results = cursor.fetchall()

print("\nR03 - DAILY TRANSACTION LIMIT ALERTS")

alert_count = 0

for result in results:
    account_id = result[0]
    transaction_date = result[1]
    total_transactions = result[2]

    alert_count += 1

    print("\nAccount ID:", account_id)
    print("Transaction Date:", transaction_date)
    print("Total Transactions:", total_transactions)
    print("Detection Rule: R03")
    print("Risk Category: High")
    print("Reason: More than 10 transactions performed in one day")

print("\nTotal R03 alerts:", alert_count)

cursor.close()
connection.close()

print("\nDatabase connection closed.")
