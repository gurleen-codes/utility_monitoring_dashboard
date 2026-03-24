import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path("db/analytics.db")
CSV_PATH = Path("data/raw_meter_data.csv")


def validate_and_clean(df: pd.DataFrame):
    errors = []

    original_count = len(df)

    df["timestamp_parsed"] = pd.to_datetime(df["timestamp"], errors="coerce")
    df["kwh_usage"] = pd.to_numeric(df["kwh_usage"], errors="coerce")
    df["voltage"] = pd.to_numeric(df["voltage"], errors="coerce")

    # validation flags
    df["is_missing_required"] = df[["meter_id", "region", "timestamp", "kwh_usage"]].isnull().any(axis=1)
    df["is_invalid_timestamp"] = df["timestamp_parsed"].isnull()
    df["is_invalid_kwh"] = df["kwh_usage"].isnull() | (df["kwh_usage"] < 0)
    df["is_invalid_voltage"] = df["voltage"].isnull() | ~df["voltage"].between(210, 250, inclusive="both")
    df["is_duplicate"] = df.duplicated(subset=["meter_id", "timestamp"], keep=False)

    df["is_bad_record"] = (
        df["is_missing_required"]
        | df["is_invalid_voltage"]
        | df["is_invalid_timestamp"]
        | df["is_invalid_kwh"]
        | df["is_duplicate"]
    )

    bad_df = df[df["is_bad_record"]].copy()
    clean_df = df[~df["is_bad_record"]].copy()

    errors.append({
        "original_count": original_count,
        "clean_count": len(clean_df),
        "bad_count": len(bad_df)
    })

    clean_df = clean_df.drop(columns=[
        "is_missing_required",
        "is_invalid_timestamp",
        "is_invalid_voltage",
        "is_duplicate",
        "is_bad_record",
        "is_invalid_kwh"
    ])

    bad_df["rejection_reason"] = bad_df.apply(
        lambda row: ",".join(
            [
                reason for reason, cond in [
                    ("missing_required", row["is_missing_required"]),
                    ("invalid_timestamp", row["is_invalid_timestamp"]),
                    ("invalid_voltage", row["is_invalid_voltage"]),
                    ("invalid_kwh", row["is_invalid_kwh"]),
                    ("duplicate", row["is_duplicate"]),
                ] if cond
            ]
        ),
        axis=1
    )

    return clean_df, bad_df, errors


def load_to_sqlite():
    df = pd.read_csv(CSV_PATH)
    clean_df, bad_df, summary = validate_and_clean(df)

    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)

    df.to_sql("raw_meter_data", conn, if_exists="replace", index=False)
    clean_df.to_sql("clean_meter_data", conn, if_exists="replace", index=False)
    bad_df.to_sql("rejected_meter_data", conn, if_exists="replace", index=False)

    conn.execute("DROP VIEW IF EXISTS dashboard_metrics")
    conn.execute("""
        CREATE VIEW dashboard_metrics AS
        SELECT
            region,
            ROUND(SUM(kwh_usage), 2) AS total_kwh,
            COUNT(DISTINCT CASE WHEN device_status = 'active' THEN meter_id END) AS active_devices,
            COUNT(CASE WHEN event_type = 'fault' THEN 1 END) AS fault_events,
            ROUND(AVG(voltage), 2) AS avg_voltage
        FROM clean_meter_data
        GROUP BY region
    """)

    conn.commit()
    conn.close()

    return summary


if __name__ == "__main__":
    result = load_to_sqlite()
    print("Load Complete:", result)