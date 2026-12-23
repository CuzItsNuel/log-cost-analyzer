import json
import csv
from collections import defaultdict, Counter

def analyze_logs(logs):

    service_stats = defaultdict(
        lambda: {"ERROR": 0, "WARNING": 0}
    )

    minute_counts = Counter()

    for log in logs:
        service = log["service"]
        level = log["level"]

        if level in ["ERROR", "WARNING"]:
            service_stats[service][level] += 1

        minute = log["date"] + " " + log["time"][:5]
        minute_counts[minute] += 1

    busiest_minute = None

    if minute_counts:
        busiest_minute = minute_counts.most_common(1)[0]

    return dict(service_stats), busiest_minute

def analyze_billing(billing_records):

    team_totals = defaultdict(
        lambda: {"cost": 0.0, "budget": 0.0}
    )

    for record in billing_records:

        team = record["team"]

        team_totals[team]["cost"] += record["cost"]

        team_totals[team]["budget"] += record["budget"]

    results = {}

    for team, totals in team_totals.items():

        cost = round(totals["cost"], 2)
        budget = round(totals["budget"], 2)

        results[team] = {
            "total_cost": cost,
            "total_budget": budget,
            "over_budget": cost > budget
        }

    return results


def save_json_report(
    service_stats,
    team_totals,
    malformed_count,
    busiest_minute
):

    report_data = {
        "services": service_stats,
        "teams": team_totals,
        "malformed_lines": malformed_count,
        "busiest_minute": busiest_minute
    }

    with open("report.json", "w") as file:

        json.dump(
            report_data,
            file,
            indent=4
        )


def save_csv_report(service_stats, team_totals):

    with open("report.csv", "w", newline="") as file:

        fieldnames = [
            "report_type",
            "name",
            "ERROR",
            "WARNING",
            "total_cost",
            "total_budget",
            "over_budget"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
