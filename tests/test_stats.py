from app.stats import peak_month

def test_peak_month_normal():
    readings = [
    {"building": "B", "month": "2026-01", "kwh": 125.5},
    {"building": "B", "month": "2026-02", "kwh": 140.0},
    {"building": "C", "month": "2026-01", "kwh": 98.2},
    {"building": "A", "month": "2026-01", "kwh": 210.0},
    {"building": "A", "month": "2026-02", "kwh": 180.0},
    ]
    assert peak_month(readings, "A") == "2026-01"

def test_peak_month_empty():
    readings =[]
    assert peak_month(readings, "C") is None

def test_peak_month_building_not_found():
    readings = [
        {"building": "B", "month": "2026-01", "kwh": 125.5},
        {"building": "B", "month": "2026-02", "kwh": 140.0},
        {"building": "C", "month": "2026-01", "kwh": 98.2},
        {"building": "A", "month": "2026-01", "kwh": 210.0},
        {"building": "A", "month": "2026-02", "kwh": 180.0},
        ]
    assert peak_month(readings, "F") is None

def test_peak_month_multiple_peaks():  #in case of > 1 max values, returns the first month
    readings = [
            {"building": "C", "month": "2026-01", "kwh": 150.0},
            {"building": "C", "month": "2026-02", "kwh": 150.0},
            {"building": "C", "month": "2026-03", "kwh": 98.2},
        ]
    assert peak_month(readings, "C") == "2026-01"  

def test_peak_month_decimals():
    readings = [ 
            {"building": "B", "month": "2026-01", "kwh": 125.5},
            {"building": "B", "month": "2026-02", "kwh": 125.52},
        ]
    assert peak_month(readings, "B") == "2026-02"