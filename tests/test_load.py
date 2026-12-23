from app.storage import load_records

def test_normal_records(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("building,month,kwh\nA,2026-01,150.5\nB,2026-02,200.0\n", encoding="utf-8")
    assert load_records(data) == [{"building": "A", "month": "2026-01", "kwh": 150.5}, {"building": "B", "month": "2026-02", "kwh": 200.0}]


def test_header_only(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("building,month,kwh\n", encoding="utf-8")
    assert load_records(data) == []


def test_bad_row(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("building,month,kwh\nA,2026-01,150.5\nB,2026-02,invalid\n", encoding="utf-8")
    assert load_records(data) == [{"building": "A", "month": "2026-01", "kwh": 150.5}]