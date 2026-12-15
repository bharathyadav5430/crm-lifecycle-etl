# Technical and Business Decisions

## 1. Technology Choices
- Python: ETL development and data processing.
- Pandas: CSV extraction, cleaning and transformation.
- SQLite: Local data warehouse.
- SQL: Business analytics and reporting.
- Unittest: Pipeline testing.

## 2. Data Quality Decisions
- Remove duplicate records.
- Quarantine records with missing required fields.
- Quarantine child records referencing unknown lead IDs.
- Preserve rejected records for investigation.

## 3. Lifecycle Decisions
- Use 2026-11-16 as the reference date.
- Renewal window is 90 days.
- Recent order window is 30 days.
- High-severity support issues take priority over renewals.
- Each lead receives one primary team assignment.

## 4. Pipeline Decisions
- Separate extraction, transformation, scoring,
  lifecycle classification and database loading.
- Store clean and quarantined records separately.
- Use SQLite table replacement for repeatable pipeline runs.
- Generate analytics using SQL queries.

## 5. Future Improvements
- Add automated data validation.
- Add database constraints and indexes.
- Add structured logging and failure alerts.
- Schedule daily pipeline execution.
- Track historical lifecycle changes.