CREATE DATABASE Banking_Transaction_System;

USE Banking_Transaction_System;

CREATE TABLE Customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    phone_number VARCHAR(15),
    city VARCHAR(50),
    state VARCHAR(50),
    registration_date DATE
);

SHOW TABLES;

DESCRIBE Customers;


USE Banking_Transaction_System;

CREATE TABLE Branches (
    branch_id VARCHAR(20) PRIMARY KEY,
    branch_name VARCHAR(100) NOT NULL UNIQUE,
    city VARCHAR(50),
    state VARCHAR(50),
    branch_manager VARCHAR(100)
);

DESCRIBE Branches;

SHOW TABLES;


USE Banking_Transaction_System;

CREATE TABLE Accounts (
    account_id VARCHAR(20) PRIMARY KEY,
    customer_id VARCHAR(20) NOT NULL,
    account_type VARCHAR(20) NOT NULL,
    branch_name VARCHAR(100) NOT NULL,
    account_open_date DATE,
    account_status VARCHAR(20) NOT NULL,
    available_balance DECIMAL(15,2),

    FOREIGN KEY (customer_id)
        REFERENCES Customers(customer_id),

    FOREIGN KEY (branch_name)
        REFERENCES Branches(branch_name),

    CHECK (account_type IN ('Savings', 'Current')),
    CHECK (account_status IN ('Active', 'Inactive', 'Blocked')),
    CHECK (available_balance >= 0)
);

DESCRIBE Accounts;
SHOW TABLES;


USE Banking_Transaction_System;

CREATE TABLE Transactions (
    transaction_id VARCHAR(30) PRIMARY KEY,
    account_id VARCHAR(20) NOT NULL,
    transaction_date DATE NOT NULL,
    transaction_time TIME NOT NULL,
    transaction_type VARCHAR(20) NOT NULL,
    transaction_amount DECIMAL(15,2) NOT NULL,
    transaction_mode VARCHAR(20) NOT NULL,
    merchant_name VARCHAR(100),
    transaction_location VARCHAR(100),
    transaction_status VARCHAR(20) NOT NULL,

    FOREIGN KEY (account_id)
        REFERENCES Accounts(account_id),

    CHECK (transaction_type IN ('Credit', 'Debit')),
    CHECK (transaction_amount > 0),
    CHECK (transaction_mode IN ('UPI', 'ATM', 'NEFT', 'IMPS', 'Card')),
    CHECK (transaction_status IN ('Success', 'Failed', 'Pending'))
);

DESCRIBE Transactions;

SHOW TABLES;


USE Banking_Transaction_System;

SELECT COUNT(*) FROM Customers;
SELECT COUNT(*) FROM Branches;
SELECT COUNT(*) FROM Accounts;
SELECT COUNT(*) FROM Transactions;

SELECT * FROM Customers;


USE Banking_Transaction_System;

-- Account indexes
CREATE INDEX idx_account_customer
ON Accounts(customer_id);

-- Transaction indexes
CREATE INDEX idx_transaction_account
ON Transactions(account_id);

CREATE INDEX idx_transaction_date
ON Transactions(transaction_date);

CREATE INDEX idx_transaction_status
ON Transactions(transaction_status);

CREATE INDEX idx_transaction_mode
ON Transactions(transaction_mode);

CREATE INDEX idx_transaction_amount
ON Transactions(transaction_amount);

SHOW CREATE TABLE Transactions;


USE Banking_Transaction_System;

SELECT 'Customers' AS Table_Name,
       COUNT(*) AS Total_Records
FROM Customers

UNION ALL

SELECT 'Branches',
       COUNT(*)
FROM Branches

UNION ALL

SELECT 'Accounts',
       COUNT(*)
FROM Accounts

UNION ALL

SELECT 'Transactions',
       COUNT(*)
FROM Transactions;



SELECT
    c.customer_id,
    c.customer_name,
    a.account_id,
    a.account_type,
    a.account_status
FROM Customers c
JOIN Accounts a
ON c.customer_id = a.customer_id;


ALTER TABLE Accounts
ADD CONSTRAINT fk_account_customer
FOREIGN KEY (customer_id)
REFERENCES Customers(customer_id);

SELECT
    c.customer_id,
    c.customer_name,
    a.account_id,
    a.account_type
FROM Customers c
JOIN Accounts a
ON c.customer_id = a.customer_id;


SELECT * FROM Customers;


SELECT * FROM Accounts;


SELECT COUNT(*) AS Total_Customers FROM Customers;

SELECT COUNT(*) AS Total_Accounts FROM Accounts;


USE Banking_Transaction_System;

ALTER TABLE Transactions
ADD CONSTRAINT fk_transaction_account
FOREIGN KEY (account_id)
REFERENCES Accounts(account_id);


SHOW CREATE TABLE Transactions;




SELECT
    a.account_id,
    a.account_type,
    t.transaction_id,
    t.transaction_date,
    t.transaction_amount,
    t.transaction_mode,
    t.transaction_status
FROM Accounts a
INNER JOIN Transactions t
ON a.account_id = t.account_id;




USE Banking_Transaction_System;

ALTER TABLE Transactions
ADD CONSTRAINT chk_transaction_status
CHECK (
    transaction_status IN ('Success', 'Failed', 'Pending')
);

ALTER TABLE Transactions
ADD CONSTRAINT chk_transaction_mode
CHECK (
    transaction_mode IN ('UPI', 'ATM', 'NEFT', 'IMPS', 'Card')
);


USE Banking_Transaction_System;


ALTER TABLE Transactions
ADD CONSTRAINT chk_transaction_status
CHECK (transaction_status IN ('Success', 'Failed', 'Pending'));

ALTER TABLE Transactions
ADD CONSTRAINT chk_transaction_mode
CHECK (transaction_mode IN ('UPI', 'ATM', 'NEFT', 'IMPS', 'Card'));


SHOW CREATE TABLE Transactions;



USE Banking_Transaction_System;


CREATE INDEX idx_transaction_account
ON Transactions(account_id);

SHOW INDEX FROM Transactions;


CREATE INDEX idx_transaction_date
ON Transactions(transaction_date);

USE Banking_Transaction_System;

SHOW INDEX FROM Transactions;


CREATE INDEX idx_transaction_status
ON Transactions(transaction_status);

CREATE INDEX idx_transaction_mode
ON Transactions(transaction_mode);

CREATE INDEX idx_date_status
ON Transactions(transaction_date, transaction_status);


USE Banking_Transaction_System;

SELECT 'Customers' AS Table_Name, COUNT(*) AS Total_Records
FROM Customers

UNION ALL

SELECT 'Branches', COUNT(*)
FROM Branches

UNION ALL

SELECT 'Accounts', COUNT(*)
FROM Accounts

UNION ALL

SELECT 'Transactions', COUNT(*)
FROM Transactions;


SELECT COUNT(*) FROM Accounts;




USE Banking_Transaction_System;

SHOW CREATE TABLE Transactions;

USE Banking_Transaction_System;

SELECT 'Customers' AS Table_Name, COUNT(*) AS Total_Records
FROM Customers

UNION ALL

SELECT 'Branches', COUNT(*)
FROM Branches

UNION ALL

SELECT 'Accounts', COUNT(*)
FROM Accounts

UNION ALL

SELECT 'Transactions', COUNT(*)
FROM Transactions;



# Task : Mission 03 – Banking Transaction Investigation Using SQL
USE Banking_Transaction_System;


# Total transactions performed by each account
SELECT
    a.account_id,
    a.customer_id,
    COUNT(t.transaction_id) AS total_transactions
FROM Accounts a
LEFT JOIN Transactions t
    ON a.account_id = t.account_id
GROUP BY a.account_id, a.customer_id
ORDER BY total_transactions DESC;


 # Top 10 accounts based on transaction count

SELECT
    account_id,
    COUNT(transaction_id) AS total_transactions
FROM Transactions
GROUP BY account_id
ORDER BY total_transactions DESC
LIMIT 10;




# Total debit amount for each customer
SELECT
    c.customer_id,
    c.customer_name,
    SUM(t.transaction_amount) AS total_debit
FROM Customers c
JOIN Accounts a
    ON c.customer_id = a.customer_id
JOIN Transactions t
    ON a.account_id = t.account_id
WHERE t.transaction_type = 'Debit'
  AND t.transaction_status = 'Success'
GROUP BY c.customer_id, c.customer_name
ORDER BY total_debit DESC;


# Total credit amount for each customer


SELECT
    c.customer_id,
    c.customer_name,
    SUM(t.transaction_amount) AS total_credit
FROM Customers c
JOIN Accounts a
    ON c.customer_id = a.customer_id
JOIN Transactions t
    ON a.account_id = t.account_id
WHERE t.transaction_type = 'Credit'
  AND t.transaction_status = 'Success'
GROUP BY c.customer_id, c.customer_name
ORDER BY total_credit DESC;

 # Transaction activity based on payment mode
 SELECT
    transaction_mode,
    COUNT(*) AS total_transactions,
    SUM(transaction_amount) AS total_amount
FROM Transactions
GROUP BY transaction_mode
ORDER BY total_transactions DESC;

# Branch-wise transaction activity
SELECT
    b.branch_name,
    b.city,
    COUNT(t.transaction_id) AS total_transactions,
    SUM(t.transaction_amount) AS total_amount
FROM Branches b
JOIN Accounts a
    ON b.branch_name = a.branch_name
JOIN Transactions t
    ON a.account_id = t.account_id
GROUP BY b.branch_name, b.city
ORDER BY total_transactions DESC;

# Failed transactions by account
SELECT
    account_id,
    COUNT(*) AS failed_transactions,
    SUM(transaction_amount) AS failed_amount
FROM Transactions
WHERE transaction_status = 'Failed'
GROUP BY account_id
ORDER BY failed_transactions DESC;

# Accounts with unusually high daily debit amounts
WITH daily_debits AS (
    SELECT
        account_id,
        transaction_date,
        SUM(transaction_amount) AS daily_debit
    FROM Transactions
    WHERE transaction_type = 'Debit'
      AND transaction_status = 'Success'
    GROUP BY account_id, transaction_date
)
SELECT
    account_id,
    transaction_date,
    daily_debit
FROM daily_debits
WHERE daily_debit > (
    SELECT AVG(daily_debit) * 2
    FROM daily_debits
)
ORDER BY daily_debit DESC;

# Accounts without any transactions
SELECT
    a.account_id,
    a.customer_id,
    a.account_type,
    a.account_status
FROM Accounts a
LEFT JOIN Transactions t
    ON a.account_id = t.account_id
WHERE t.transaction_id IS NULL;

# Daily transaction trends
SELECT
    transaction_date,
    COUNT(*) AS total_transactions,
    SUM(transaction_amount) AS total_amount
FROM Transactions
GROUP BY transaction_date
ORDER BY transaction_date;


# Monthly transaction trends
SELECT
    YEAR(transaction_date) AS transaction_year,
    MONTH(transaction_date) AS transaction_month,
    COUNT(*) AS total_transactions,
    SUM(transaction_amount) AS total_amount
FROM Transactions
GROUP BY
    YEAR(transaction_date),
    MONTH(transaction_date)
ORDER BY
    transaction_year,
    transaction_month;

    # Customers with the highest transaction activity
    SELECT
    c.customer_id,
    c.customer_name,
    COUNT(t.transaction_id) AS total_transactions,
    SUM(t.transaction_amount) AS total_amount
FROM Customers c
JOIN Accounts a
    ON c.customer_id = a.customer_id
JOIN Transactions t
    ON a.account_id = t.account_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_transactions DESC
LIMIT 10;

# Transactions performed in different locations
SELECT
    transaction_location,
    COUNT(*) AS total_transactions,
    SUM(transaction_amount) AS total_amount
FROM Transactions
GROUP BY transaction_location
ORDER BY total_transactions DESC;


# Accounts with repeated failed transactions
SELECT
    account_id,
    COUNT(*) AS failed_transactions,
    SUM(transaction_amount) AS failed_amount
FROM Transactions
WHERE transaction_status = 'Failed'
GROUP BY account_id
HAVING COUNT(*) >= 2
ORDER BY failed_transactions DESC;

# Identify accounts where transaction activity has increased compared with the previous month
WITH RECURSIVE months AS (
    SELECT
        CAST(
            DATE_FORMAT(MIN(transaction_date), '%Y-%m-01')
            AS DATE
        ) AS month_start
    FROM Transactions

    UNION ALL

    SELECT month_start + INTERVAL 1 MONTH
    FROM months
    WHERE month_start + INTERVAL 1 MONTH <= (
        SELECT CAST(
            DATE_FORMAT(MAX(transaction_date), '%Y-%m-01')
            AS DATE
        )
        FROM Transactions
    )
),
monthly_activity AS (
    SELECT
        a.account_id,
        m.month_start,
        COUNT(t.transaction_id) AS total_transactions
    FROM Accounts a
    CROSS JOIN months m
    LEFT JOIN Transactions t
        ON a.account_id = t.account_id
        AND t.transaction_date >= m.month_start
        AND t.transaction_date < m.month_start + INTERVAL 1 MONTH
    GROUP BY a.account_id, m.month_start
),
comparison AS (
    SELECT
        account_id,
        month_start,
        total_transactions,
        LAG(total_transactions) OVER (
            PARTITION BY account_id
            ORDER BY month_start
        ) AS previous_month_transactions
    FROM monthly_activity
)
SELECT
    account_id,
    month_start,
    previous_month_transactions,
    total_transactions AS current_month_transactions
FROM comparison
WHERE total_transactions > previous_month_transactions
ORDER BY month_start, account_id;




























