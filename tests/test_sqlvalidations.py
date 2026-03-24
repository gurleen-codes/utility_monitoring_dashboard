from src.sql_checks import table_exists, get_row_count, get_columns

def test_clean_table_exists():
    assert table_exists("clean_meter_data")


def test_rejected_table_exists():
    assert table_exists("rejected_meter_data")


def test_dashboard_view_exists():
    assert table_exists("dashboard_metrics")


def test_clean_table_has_rows():
    assert get_row_count("clean_meter_data") > 0


def test_expected_columns_exist():
    expected = {
        "meter_id", "region", "timestamp", "kwh_usage",
        "voltage", "event_type", "device_status", "timestamp_parsed"
    }
    actual = set(get_columns("clean_meter_data"))
    assert expected.issubset(actual)