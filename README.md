# Log & Cost Analyzer

## Project Overview

Log & Cost Analyzer is an advanced Python project that analyses application logs and billing records to identify services generating errors and warnings, as well as teams exceeding their allocated budgets.

The application processes log files and CSV billing data, calculates statistics, displays formatted tables in the terminal and generates JSON and CSV reports.

## Features

### Log Analysis
- Reads and processes application log files.
- Counts ERROR and WARNING entries for each service.
- Skips malformed log entries without crashing.
- Reports the number of malformed lines.
- Identifies the busiest minute in the application logs.

### Billing Analysis
- Reads billing records from a CSV file.
- Calculates total costs for each team.
- Calculates total budgets for each team.
- Identifies teams that exceed their budgets.

### Report Generation
- Displays formatted results using tabulate.
- Generates a structured `report.json` file.
- Generates a combined `report.csv` file.
- Handles missing input files with a clear error message and exits with status code 1.

## Technologies Used

- Python 3.10+
- CSV
- JSON
- Tabulate
- Collections Module
- Command-Line Arguments (sys.argv)
- Virtual Environments
- Modular Programming

## Project Structure

```text
log-cost-analyzer/
│
├── .venv/
├── main.py
├── parsers.py
├── report.py
├── app.log
├── billing.csv
├── requirements.txt
├── .gitignore
├── report.json
├── report.csv
└── README.md
```

**Note:** The `.venv/` directory is excluded from the GitHub repository using `.gitignore`.

## Requirements

- Python 3.10 or newer.
- pip (Python package installer).

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/log-cost-analyzer.git
```

**2. Navigate into the project folder**

```bash
cd log-cost-analyzer
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment**

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

macOS/Linux:

```bash
source .venv/bin/activate
```

**5. Install the required packages**

```bash
pip install -r requirements.txt
```

## How to Run

Run the application by providing the log file and billing file as command-line arguments:

```bash
python main.py app.log billing.csv
```

## Expected Results

### Service Log Analysis

| Service | ERROR | WARNING |
|---|---:|---:|
| web | 2 | 5 |
| db | 2 | 3 |
| auth | 1 | 2 |
| payments | 1 | 1 |

### Team Billing Analysis

| Team | Total Cost | Total Budget | Over Budget? |
|---|---:|---:|---|
| platform | 1646.15 | 2050.00 | No |
| data | 1700.80 | 1500.00 | Yes |
| analytics | 665.10 | 1000.00 | No |
| payments | 1961.05 | 1950.00 | Yes |

The application should also report:

```text
Malformed log lines skipped: 2
```

## Generated Reports

After successful execution, two report files are created:

- **report.json:** Contains structured service statistics, team billing analysis and malformed log counts.
- **report.csv:** Contains combined service and billing statistics.

## Error Handling

The application:
- Skips malformed application log entries.
- Counts malformed entries.
- Displays a clear error when an input file is missing.
- Exits with status code 1 when an input file cannot be found.

## Author

Adieme Emmanuel
