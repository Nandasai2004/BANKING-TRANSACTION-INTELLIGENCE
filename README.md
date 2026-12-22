# Banking Transaction Intelligence

**MODEL HACKATHON – DAY 02**

A data analytics project designed to process banking transactions, manage banking data, analyse transaction patterns, and identify potentially suspicious activities.

## 1. Project Overview

The Banking Transaction Intelligence project focuses on analysing banking transactions using Python, MySQL, SQL, and Tableau.

The project includes data cleaning, database development, transaction analysis, suspicious activity detection, and interactive dashboard creation.

## 2. Project Objectives

- Process and clean banking transaction data.
- Design a structured banking database.
- Analyse debit and credit transactions.
- Identify failed and unusual transactions.
- Detect potentially suspicious banking activities.
- Create an interactive monitoring dashboard.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing |
| Pandas | Data cleaning and analysis |
| Jupyter Notebook | Python development |
| MySQL | Database management |
| SQL | Data querying and investigation |
| SQLAlchemy | Python and MySQL connection |
| Tableau | Dashboard and visualisation |
| GitHub | Project documentation and version control |

## 4. Project Workflow

### Mission 01 – Build the Transaction Processing Pipeline Using Python

- Loaded banking CSV datasets using Pandas.
- Checked missing and duplicate records.
- Cleaned customer, account, branch, and transaction data.
- Corrected date and time formats.
- Validated customer IDs, account IDs, and transaction amounts.
- Prepared cleaned datasets for database storage.

### Mission 02 – Design the Banking Database Using MySQL

Created a database named `Banking_Transaction_System`.

Created the following tables:

1. Customers
2. Accounts
3. Branches
4. Transactions

**Database implementation:**
- Defined primary keys and foreign keys.
- Established relationships between tables.
- Applied constraints to maintain data integrity.
- Connected Python with MySQL using SQLAlchemy.
- Imported cleaned datasets into MySQL.

### Mission 03 – Perform Banking Transaction Analysis Using SQL

Performed SQL queries to analyse banking activities.

The analysis included:

- Total transactions per account.
- Top 10 active accounts.
- Total debit and credit amounts.
- Payment mode analysis.
- Branch-wise transaction activity.
- Failed transactions by account.
- Daily and monthly transaction trends.
- Customers with highest transaction activity.
- Accounts without transactions.
- Repeated failed transactions.
- Unusually high daily debit activity.

### Mission 04 – Develop a Suspicious Activity Detection Engine Using Python

Developed Python-based detection rules to identify potentially suspicious transactions.

**Detection Rules:**

| Rule | Description |
|---|---|
| R01 | High-value transactions |
| R02 | Multiple transactions within 10 minutes |
| R03 | More than 10 transactions in one day |
| R04 | Transactions from distant locations within a short time |
| R05 | Multiple failed transactions followed by success |
| R06 | Transactions from inactive or blocked accounts |
| R07 | Unusually high daily debit amounts |

Generated a suspicious activity report containing:

- Transaction ID
- Account ID
- Transaction Amount
- Detection Rule
- Risk Category
- Reason for Flagging

Risk categories were used to classify suspicious activity for further investigation.

### Mission 05 – Develop a Banking Monitoring Dashboard Using Tableau

Created an interactive banking monitoring dashboard using Tableau.

**Dashboard Components:**

1. Total Transaction Count
2. Total Debit and Credit Amounts
3. Daily Transaction Trends
4. Monthly Transaction Trends
5. Top 10 Active Accounts
6. Transaction Mode Analysis
7. Failed Transaction Count
8. Suspicious Transaction Count
9. Risk Category Distribution
10. Branch-wise Transaction Activity

**Dashboard Filters:**
- Transaction Date
- Branch
- Transaction Mode
- Risk Category

## 5. Data Flow

```text
Banking CSV Datasets
        |
        v
Python Data Cleaning
        |
        v
Cleaned Banking Datasets
        |
        v
MySQL Database
        |
        v
SQL Transaction Analysis
        |
        v
Python Suspicious Activity Detection
        |
        v
Suspicious Activity Report
        |
        v
Tableau Dashboard
        |
        v
Banking Transaction Monitoring
```

## 6. Project Outcomes

- Successfully processed banking datasets using Python.
- Created a relational banking database using MySQL.
- Performed transaction analysis using SQL.
- Developed suspicious activity detection rules using Python.
- Generated a suspicious activity report.
- Created an interactive Tableau dashboard.
- Improved understanding of banking data analysis and monitoring.

## 7. Conclusion

The Banking Transaction Intelligence project helped us understand and analyse banking transactions using different technologies.

We cleaned the datasets using Python, stored the data in MySQL, and performed transaction analysis using SQL. We also developed Python-based rules to identify suspicious transactions and created an interactive dashboard using Tableau.

Overall, this project improved our knowledge of Python, SQL, MySQL, and Tableau and showed how data analysis can help banks monitor transactions and identify unusual activities.

## 8. Team Members

| Name | HCL ID | College ID | Department |
|---|---|---|---|
| Kannaiahgari Tharun | HCLTFP2264194 | 23BTRCO043 | CSE-IOT |
| Gorlamandala Nanda Sai | HCLTFP2262836 | 23BTRCL042 | CSE-AIML |
| Mareddy Sainath Reddy | HCLTFP2265832 | 23BTRCL213 | CSE-AIML |
| Pavan Yadav C | HCLTFP2302002 | 23BTRCB027 | CSE-CSBS |

---

**MODEL HACKATHON – DAY 02**

*Banking Transaction Intelligence – Data Processing, Analysis and Monitoring*
