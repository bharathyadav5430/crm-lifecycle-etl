# CRM Lifecycle ETL Pipeline

## Project Overview
This project builds a CRM Lifecycle ETL pipeline using Python, Pandas, SQLite and SQL.

It extracts CRM data from CSV files, cleans and transforms records, calculates lead scores, classifies leads into lifecycle stages, routes them to business teams, and generates analytics reports.

## Technologies Used
- Python
- Pandas
- SQLite
- SQL
- Unittest
- Visual Studio Code

## Project Structure
```text
crm-lifecycle-etl/
├── data/raw/
├── output/
├── src/
├── tests/
├── sql/
├── docs/
├── README.md
└── requirements.txt
```

## Setup Instructions

1. Clone or download the project.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the ETL Pipeline

```bash
python src/main.py
```

## Run SQL Analytics

```bash
python src/run_analytics.py
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Data Quality
The pipeline identifies duplicate records, missing required fields and orphan records. Invalid records are quarantined for investigation.

## Lifecycle Management
Leads are classified into lifecycle stages and routed to appropriate teams based on business rules and priority.

## Documentation
- `docs/lifecycle_design.md` – Lifecycle classification and routing rules.
- `docs/decisions.md` – Technical and business decisions.

## Output
The pipeline generates cleaned datasets, quarantined records, team routing queues and a SQLite database.

## Author
Bharath Yadav Yerragadda