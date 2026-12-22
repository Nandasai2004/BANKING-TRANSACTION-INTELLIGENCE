
import mysql.connector

# R05: Repeated Failed Transactions Followed by Success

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
    transaction_date,
    transaction_time,
    transaction_amount,
    transaction_status
FROM transaction_logs
WHERE account_id IS NOT NULL
  AND transaction_date IS NOT NULL
  AND transaction_time IS NOT NULL
ORDER BY account_id, transaction_date, transaction_time;
"""

cursor.execute(query)
transactions = cursor.fetchall()

print("Total transactions fetched:", len(transactions))

account_transactions = {}

for transaction in transactions:
    account_id = transaction[1]

    if account_id not in account_transactions:
        account_transactions[account_id] = []

    account_transactions[account_id].append(transaction)

print("\nR05 - FAILED TRANSACTIONS FOLLOWED BY SUCCESS")

alerts = {}

for account_id, records in account_transactions.items():

    failed_transactions = []

    for transaction in records:

        transaction_id = transaction[0]
        amount = transaction[4]
        status = transaction[5]

        if status == "Failed":
            failed_transactions.append(transaction)

        elif status == "Success":

            if len(failed_transactions) >= 2:

                for failed in failed_transactions:
                    alerts[failed[0]] = (
                        account_id,
                        failed[4],
                        "Failed"
                    )

                alerts[transaction_id] = (
                    account_id,
                    amount,
                    "Success"
                )

            # Reset after every successful transaction
            failed_transactions = []

        else:
            # Reset the sequence for other statuses
            failed_transactions = []

for transaction_id, details in alerts.items():

    account_id, amount, status = details

    print("\nTransaction ID:", transaction_id)
    print("Account ID:", account_id)
    print("Amount: ₹", amount)
    print("Transaction Status:", status)
    print("Detection Rule: R05")
    print("Risk Category: High")
    print("Reason: Repeated failed transactions followed by success")

print("\nTotal R05 alerts:", len(alerts))

cursor.close()
connection.close()

print("\nDatabase connection closed.")
