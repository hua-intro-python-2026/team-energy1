from app.rules import usage_level

def test_normal_usage():
    assert usage_level(150) == "normal"

def test_normal_usage_again():
    assert usage_level(100) == "normal"

def test_high_usage():
    assert usage_level(200) == "high"

def test_super_high_usage():
    assert usage_level(300) == "high"

def test_low_usage():
    assert usage_level(0) == "low"
