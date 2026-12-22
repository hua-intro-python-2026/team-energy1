from app.storage import save_records

def test_save_records_normal(tmp_path):
    data = tmp_path / "records.csv"
    records = [
        {"building": "A", "month": "2026-01", "kwh": 210.0},
        {"building": "B", "month": "2026-01", "kwh": 125.5},
    ]
    count = save_records(records, data)
    assert count == 2
    lines = data.read_text(encoding="utf-8").splitlines()
    assert lines[0] == "building,month,kwh"
    assert lines[1] == "A,2026-01,210.0"
    assert lines[2] == "B,2026-01,125.5"

def test_save_records_overwrites_existing(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("old content\n", encoding="utf-8")
    records = [{"building": "C", "month": "2026-02", "kwh": 99.0}]
    count = save_records(records, data)
    assert count == 1
    lines = data.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 2
    assert lines[0] == "building,month,kwh"
    assert lines[1] == "C,2026-02,99.0"

def test_save_records_empty(tmp_path):
    data = tmp_path / "records.csv"
    count = save_records([], data)
    assert count == 0
    lines = data.read_text(encoding="utf-8").splitlines()
    assert lines == ["building,month,kwh"]

def test_save_records_with_comma(tmp_path):
    data = tmp_path / "records.csv"
    records = [{"building": "Building A, West", "month": "2026-01", "kwh": 150.0}]
    count = save_records(records, data)
    assert count == 1
    lines = data.read_text(encoding="utf-8").splitlines()
    assert lines[0] == "building,month,kwh"
    assert lines[1] == '"Building A, West",2026-01,150.0'