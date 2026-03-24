import sqlite3
import time
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options
DB_PATH = Path("db/analytics.db")
APP_URL = "http://localhost:8501"

def get_expected_metrics(region=None):
	conn = sqlite3.connect(DB_PATH)
    base = """
        SELECT
            ROUND(SUM(kwh_usage), 2) AS total_kwh,
            COUNT(DISTINCT CASE WHEN device_status='active' THEN meter_id END) AS active_devices,
            COUNT(CASE WHEN event_type='fault' THEN 1 END) AS fault_events,
            ROUND(AVG(voltage), 2) AS avg_voltage
        FROM clean_meter_data
    """
    if region:
        base += f" WHERE region = '{region}'"
    row = conn.execute(base).fetchone()
    conn.close()
    return row


def create_driver():
    options = Options()
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    return driver


def test_dashboard_page_loads():
    driver = create_driver()
    driver.get(APP_URL)
    assert "Utility Monitoring Dashboard" in driver.page_source
    driver.quit()


def test_kpis_are_displayed():
    driver = create_driver()
    driver.get(APP_URL)
    page = driver.page_source
    assert "Total kWh" in page
    assert "Active Devices" in page
    assert "Fault Events" in page
    assert "Average Voltage" in page
    driver.quit()