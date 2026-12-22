
import mysql.connector
from datetime import timedelta

# R04: Transactions in Distant Locations Within a Short Time

TIME_WINDOW = timedelta(minutes=60)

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
    transaction_id,
    account_id,
    TIMESTAMP(transaction_date, transaction_time) AS transaction_datetime,
    transaction_amount,
    transaction_location
FROM transaction_logs
WHERE account_id IS NOT NULL
  AND transaction_date IS NOT NULL
  AND transaction_time IS NOT NULL
  AND transaction_location IS NOT NULL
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
    location = transaction[4]

    if account_id not in account_transactions:
        account_transactions[account_id] = []

    account_transactions[account_id].append(
        (transaction_id, transaction_datetime, amount, location)
    )

# Detect transactions from different locations within 60 minutes
print("\nR04 - DISTANT LOCATION ALERTS")

alerts = {}

for account_id, records in account_transactions.items():

    for i in range(len(records)):

        for j in range(i + 1, len(records)):

            first = records[i]
            second = records[j]

            time_difference = second[1] - first[1]

            if time_difference > TIME_WINDOW:
                break

            if first[3] != second[3]:

                alerts[first[0]] = (
                    account_id, first[1], first[2], first[3]
                )

                alerts[second[0]] = (
                    account_id, second[1], second[2], second[3]
                )

# Display alerts
for transaction_id, details in alerts.items():

    account_id, transaction_datetime, amount, location = details

    print("\nTransaction ID:", transaction_id)
    print("Account ID:", account_id)
    print("Date and Time:", transaction_datetime)
    print("Amount: ₹", amount)
    print("Location:", location)
    print("Detection Rule: R04")
    print("Risk Category: High")
    print("Reason: Different transaction locations detected within 60 minutes")

print("\nTotal R04 alerts:", len(alerts))

cursor.close()
connection.close()

print("\nDatabase connection closed.")
