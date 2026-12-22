
import mysql.connector

# R06: Transactions Using Inactive or Blocked Accounts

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
    a.account_status
FROM transaction_logs t
JOIN account_master a
    ON t.account_id = a.account_id
WHERE LOWER(a.account_status) IN ('inactive', 'blocked');
"""

cursor.execute(query)
transactions = cursor.fetchall()

print("\nR06 - INACTIVE OR BLOCKED ACCOUNT ALERTS")

alert_count = 0

for transaction in transactions:
    transaction_id = transaction[0]
    account_id = transaction[1]
    amount = transaction[2]
    account_status = transaction[3]

    alert_count += 1

    print("\nTransaction ID:", transaction_id)
    print("Account ID:", account_id)
    print("Amount: ₹", amount)
    print("Detection Rule: R06")
    print("Risk Category: High")
    print("Reason: Transaction performed using an", account_status, "account")

print("\nTotal R06 alerts:", alert_count)

cursor.close()
connection.close()

print("\nDatabase connection closed.")
