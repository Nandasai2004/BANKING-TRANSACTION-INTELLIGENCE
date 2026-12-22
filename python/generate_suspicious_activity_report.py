
import csv
import subprocess
import sys
from pathlib import Path

# Project folders
PROJECT_FOLDER = Path(__file__).resolve().parent.parent
REPORT_FOLDER = PROJECT_FOLDER / "reports"

# Existing detection rule files
RULE_FILES = [
    ("R01", "rule_r01_high_value.py"),
    ("R02", "rule_r02_multiple_transactions.py"),
    ("R03", "rule_r03_daily_transaction_limit.py"),
    ("R04", "rule_r04_distant_locations.py"),
    ("R05", "rule_r05_failed_then_success.py"),
    ("R06", "rule_r06_inactive_accounts.py"),
    ("R07", "rule_r07_unusual_debit_activity.py")
]

def extract_alerts(output, rule_name):
    alerts = []
    current_alert = None

    for line in output.splitlines():
        line = line.strip()

        if line.startswith("Transaction ID:"):
            if current_alert:
                alerts.append(current_alert)

            current_alert = {
                "Transaction ID": line.split(":", 1)[1].strip(),
                "Account ID": "",
                "Amount": "",
                "Detection Rule": rule_name,
                "Risk Category": "",
                "Reason": ""
            }

        elif current_alert and ":" in line:
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()

            if key == "Account ID":
                current_alert["Account ID"] = value

            elif key == "Amount":
                current_alert["Amount"] = value

            elif key == "Detection Rule":
                current_alert["Detection Rule"] = value

            elif key == "Risk Category":
                current_alert["Risk Category"] = value

            elif key == "Reason":
                current_alert["Reason"] = value

    if current_alert:
        alerts.append(current_alert)

    return alerts


all_alerts = []

print("BANKING TRANSACTION INTELLIGENCE")
print("GENERATING SUSPICIOUS ACTIVITY REPORT")

for rule_name, file_name in RULE_FILES:
    script_path = PROJECT_FOLDER / "src" / file_name

    print(f"\nRunning {rule_name}...")

    if not script_path.exists():
        raise FileNotFoundError(f"Missing rule file: {script_path}")

    result = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=PROJECT_FOLDER,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print(result.stdout)
        print(result.stderr)
        raise RuntimeError(f"{rule_name} failed. Report was not generated.")

    alerts = extract_alerts(result.stdout, rule_name)
    all_alerts.extend(alerts)

    print(f"{rule_name} alerts collected: {len(alerts)}")

# Save the consolidated CSV report
REPORT_FOLDER.mkdir(exist_ok=True)

report_path = REPORT_FOLDER / "suspicious_activity_report.csv"

columns = [
    "Transaction ID",
    "Account ID",
    "Amount",
    "Detection Rule",
    "Risk Category",
    "Reason"
]

with open(report_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(all_alerts)

print("\nREPORT GENERATED SUCCESSFULLY!")
print("Total alert records:", len(all_alerts))
print("Report saved at:", report_path)
