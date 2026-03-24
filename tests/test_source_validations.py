import pandas as pd
from src.validations import (
    check_missing_values,
    check_duplicate_keys,
    check_valid_timestamps,
    check_impossible_kwh,
    check_voltage_range,
)
CSV_PATH = "data/raw_meter_data.csv"
def test_no_missing_required_values():
    df = pd.read_csv(CSV_PATH)
    assert check_missing_values(df)

def test_no_duplicate_meter_timestamp():
    df = pd.read_csv(CSV_PATH)
    assert check_duplicate_keys(df)


def test_valid_timestamps():
    df = pd.read_csv(CSV_PATH)
    assert check_valid_timestamps(df)


def test_no_negative_kwh():
    df = pd.read_csv(CSV_PATH)
    assert check_impossible_kwh(df)


def test_voltage_in_expected_range():
    df = pd.read_csv(CSV_PATH)
    assert check_voltage_range(df)