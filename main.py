import sys

from tabulate import tabulate

from parsers import parse_logs, parse_billing

from report import (
    analyze_logs,
    analyze_billing,
    save_json_report,
    save_csv_report
)

def main():

    if len(sys.argv) != 3:
        print("Usage: python main.py app.log billing.csv")
        sys.exit(1)

    log_file = sys.argv[1]
    billing_file = sys.argv[2]

    try:

        logs, malformed_count = parse_logs(log_file)

        billing_records = parse_billing(billing_file)

    except FileNotFoundError as error:

        print(f"Error: Input file not found: {error.filename}")

        sys.exit(1)

    service_stats, busiest_minute = analyze_logs(logs)

    team_totals = analyze_billing(billing_records)

    print("\nSERVICE LOG REPORT\n")

    service_table = []

    for service, stats in service_stats.items():

        service_table.append([
            service,
            stats["ERROR"],
            stats["WARNING"]
        ])

    print(
        tabulate(
            service_table,
            headers=["Service", "ERROR", "WARNING"],
            tablefmt="grid"
        )
    )

    print("\nTEAM BILLING REPORT\n")

    team_table = []

    for team, totals in team_totals.items():

        team_table.append([
            team,
            f'{totals["total_cost"]:.2f}',
            f'{totals["total_budget"]:.2f}',
            "Yes" if totals["over_budget"] else "No"
        ])

    print(
        tabulate(
            team_table,
            headers=[
                "Team",
                "Total Cost",
                "Total Budget",
                "Over Budget?"
            ],
            tablefmt="grid"
        )
    )

    print(f"\nMalformed log lines skipped: {malformed_count}")

    if busiest_minute:
        print(
            f"Busiest minute: {busiest_minute[0]} "
            f"({busiest_minute[1]} events)"
        )

    save_json_report(
        service_stats,
        team_totals,
        malformed_count,
        busiest_minute
    )

    save_csv_report(service_stats, team_totals)

    print("\nReports saved: report.json and report.csv")


if __name__ == "__main__":
    main()