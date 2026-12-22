
import mysql.connector

# R01: High-Value Transaction Detection

HIGH_VALUE_THRESHOLD = 100000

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
    transaction_amount
FROM transaction_logs;
"""

cursor.execute(query)
transactions = cursor.fetchall()

print("Total transactions fetched:", len(transactions))

# Check high-value transactions
print("\nR01 - HIGH VALUE TRANSACTION ALERTS")

alert_count = 0
skipped_count = 0

for transaction in transactions:
    transaction_id = transaction[0]
    account_id = transaction[1]
    amount = transaction[2]

    # Skip records with missing transaction amounts
    if amount is None:
        skipped_count += 1
        continue

    # Detect transactions above the threshold
    if amount > HIGH_VALUE_THRESHOLD:
        alert_count += 1

        print("\nTransaction ID:", transaction_id)
        print("Account ID:", account_id)
        print("Amount: ₹", amount)
        print("Detection Rule: R01")
        print("Risk Category: High")
        print("Reason: Transaction amount exceeds ₹1,00,000")

print("\nTotal high-value alerts:", alert_count)
print("Records skipped due to missing amounts:", skipped_count)

cursor.close()
connection.close()

print("\nDatabase connection closed.")
