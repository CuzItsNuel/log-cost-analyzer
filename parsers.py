import csv

def parse_logs(file_path):
    logs = []
    malformed_count = 0

    with open(file_path, "r") as file:

        for line in file:
            line = line.strip()

            if not line:
                continue

            try:
                date, time, level, service, message = line.split(" ", 4)

                logs.append({
                    "date": date,
                    "time": time,
                    "level": level,
                    "service": service,
                    "message": message
                })

            except ValueError:
                malformed_count += 1
                continue

    return logs, malformed_count

def parse_billing(file_path):
    billing_records = []

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            billing_records.append({
                "team": row["team"],
                "service": row["service"],
                "month": row["month"],
                "cost": float(row["cost"]),
                "budget": float(row["budget"])
            })

    return billing_records