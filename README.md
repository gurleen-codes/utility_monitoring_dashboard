# Automated Data-to-Dashboard Validation Framework

This project is a small end-to-end QA framework built to validate data across multiple layers of an analytics workflow: source data, transformation logic, SQL reporting outputs, and dashboard display.

The goal was to simulate a real-world analytics validation scenario where raw utility-monitoring data is ingested, cleaned, loaded into a database, aggregated for reporting, and displayed on a dashboard. Automated checks are then used to confirm that the data is accurate at every stage.

## Why I built this

I wanted to create a project that reflects the kind of QA work involved in data and analytics systems, not just UI testing. This project focuses on validating:

- source data quality
- transformation and cleansing logic
- SQL reporting outputs
- dashboard KPI accuracy
- UI-to-backend reconciliation

It is designed to show practical skills in Python automation, SQL validation, Selenium-based dashboard testing, and layered QA strategy.

## Tech stack

- Python
- pandas
- SQLite
- Streamlit
- pytest
- Selenium

## Project flow

The project follows this pipeline:

`Raw CSV data → Python validation/transformation → SQLite tables/views → Streamlit dashboard → pytest + Selenium validation`

## Dataset

The dataset is utility-themed and includes fields such as:

- `meter_id`
- `region`
- `timestamp`
- `kwh_usage`
- `voltage`
- `event_type`
- `device_status`

The raw dataset includes both valid records and intentionally bad records so that validation logic can be tested.

Examples of bad data handled in this project include:
- missing required values
- duplicate meter/timestamp combinations
- invalid timestamps
- negative usage values
- voltage values outside the expected range

## Validation layers

### 1. Source-level validation
The raw dataset is checked for:
- missing required fields
- duplicate records
- invalid timestamps
- impossible usage values
- invalid voltage ranges

### 2. Transformation-level validation
The Python transformation logic:
- parses timestamps
- converts numeric fields
- flags bad records
- separates valid and rejected records
- ensures bad records are tracked instead of silently ignored

### 3. Warehouse-level validation
SQLite is used as the reporting layer. The project validates that:
- raw, clean, and rejected tables are created correctly
- reporting views exist
- schema/columns are as expected
- SQL outputs match expected values

### 4. Dashboard-level validation
A Streamlit dashboard displays key metrics and allows filtering by region. Selenium and pytest are used to verify that:
- the page loads successfully
- KPIs are displayed
- filters update results
- dashboard values match backend SQL calculations

## Dashboard KPIs

The dashboard displays:
- Total kWh
- Active Devices
- Fault Events
- Average Voltage

It also includes a region filter to test dynamic KPI updates.

## Project structure

```bash
automated-data-dashboard-validation/
│
├── data/
│   └── raw_meter_data.csv
│
├── db/
│   └── analytics.db
│
├── src/
│   ├── load_transform.py
│   ├── validations.py
│   ├── sql_checks.py
│   └── app.py
│
├── tests/
│   ├── test_source_validations.py
│   ├── test_sql_validations.py
│   └── test_dashboard_ui.py
│
├── requirements.txt
└── README.md
