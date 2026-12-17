from app.filters import readings_for
from app.records import SAMPLE

def test_building_b():
    assert readings_for(SAMPLE, "B") == [SAMPLE[0], SAMPLE[1]]

def test_unknown_building():
    assert readings_for(SAMPLE, "D") == []

def test_empty_reading():
    assert readings_for([], "B") == []