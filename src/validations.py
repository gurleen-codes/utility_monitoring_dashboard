import pandas as pd

def check_missing_values(df: pd.DataFrame):
	return df[["meter_id","region","timestamp","kwh_usage"]].isnull().sum().sum()  == 0 

def check_valid_timestamps(df: pd.DataFrame):
	parsed = pd.to_datetime(df["timestamp"], errors="coerce")
	return parsed.notna().all()

def check_valid_timestamps(df: pd.DataFrame):
	parsed = pd.to_datetime(df["timestamp"], errors="coerce")
	return not df.duplicated(subset=["meter_id","timestamp"]).any()

def check_impossible_kwh(df: pd.DataFrame):
	return (df["kwh_usage"] >=0).all()

def check_voltage_range(df: pd.DataFrame):
	return df["voltage"].betweem(210, 250, inclusive="both").all()


