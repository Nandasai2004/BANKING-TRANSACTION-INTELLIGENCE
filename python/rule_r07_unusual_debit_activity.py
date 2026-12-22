
import mysql.connector

# R07: Unusually High Debit Activity

MULTIPLIER = 2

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
    t.transaction_id,
    t.account_id,
    t.transaction_amount,
    account_avg.average_debit
FROM transaction_logs t
JOIN (
    SELECT
        account_id,
        AVG(transaction_amount) AS average_debit
    FROM transaction_logs
    WHERE transaction_type = 'Debit'
      AND transaction_amount IS NOT NULL
      AND account_id IS NOT NULL
    GROUP BY account_id
) account_avg
ON t.account_id = account_avg.account_id
WHERE t.transaction_type = 'Debit'
  AND t.transaction_amount IS NOT NULL;
"""

cursor.execute(query)
transactions = cursor.fetchall()

print("\nR07 - UNUSUALLY HIGH DEBIT ACTIVITY ALERTS")

alert_count = 0

for transaction in transactions:
    transaction_id = transaction[0]
    account_id = transaction[1]
    amount = transaction[2]
    average_debit = transaction[3]

    threshold = average_debit * MULTIPLIER

    if amount > threshold:
        alert_count += 1

        print("\nTransaction ID:", transaction_id)
        print("Account ID:", account_id)
        print("Amount: ₹", amount)
        print("Average Debit: ₹", round(average_debit, 2))
        print("Detection Threshold: ₹", round(threshold, 2))
        print("Detection Rule: R07")
        print("Risk Category: High")
        print("Reason: Debit amount is more than twice the account's average debit")

print("\nTotal R07 alerts:", alert_count)

cursor.close()
connection.close()

print("\nDatabase connection closed.")
