
import mysql.connector
from datetime import timedelta

# R02: Multiple Transactions Within 10 Minutes

TIME_WINDOW = timedelta(minutes=10)

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="banking_intelligence"
)

print("Connected to Banking Intelligence Database!")

cursor = connection.cursor()

# Fetch transactions with date and time
query = """
SELECT
    transaction_id,
    account_id,
    TIMESTAMP(transaction_date, transaction_time) AS transaction_datetime,
    transaction_amount
FROM transaction_logs
WHERE account_id IS NOT NULL
  AND transaction_date IS NOT NULL
  AND transaction_time IS NOT NULL
ORDER BY account_id, transaction_datetime;
"""

cursor.execute(query)
transactions = cursor.fetchall()

print("Total transactions fetched:", len(transactions))

# Group transactions by account
account_transactions = {}

for transaction in transactions:
    transaction_id = transaction[0]
    account_id = transaction[1]
    transaction_datetime = transaction[2]
    amount = transaction[3]

    if account_id not in account_transactions:
        account_transactions[account_id] = []

    account_transactions[account_id].append(
        (transaction_id, transaction_datetime, amount)
    )

# Detect multiple transactions within 10 minutes
print("\nR02 - MULTIPLE TRANSACTIONS WITHIN 10 MINUTES")

alerts = {}

for account_id, account_records in account_transactions.items():

    for i in range(len(account_records)):

        for j in range(i + 1, len(account_records)):

            first_transaction = account_records[i]
            second_transaction = account_records[j]

            time_difference = (
                second_transaction[1] - first_transaction[1]
            )

            if time_difference > TIME_WINDOW:
                break

            alerts[first_transaction[0]] = (
                account_id,
                first_transaction[1],
                first_transaction[2]
            )

            alerts[second_transaction[0]] = (
                account_id,
                second_transaction[1],
                second_transaction[2]
            )

# Display alerts
for transaction_id, details in alerts.items():

    account_id, transaction_datetime, amount = details

    print("\nTransaction ID:", transaction_id)
    print("Account ID:", account_id)
    print("Date and Time:", transaction_datetime)
    print("Amount: ₹", amount)
    print("Detection Rule: R02")
    print("Risk Category: Medium")
    print("Reason: Multiple transactions detected within 10 minutes")

print("\nTotal R02 alerts:", len(alerts))

cursor.close()
connection.close()

print("\nDatabase connection closed.")
