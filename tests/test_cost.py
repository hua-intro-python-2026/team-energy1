from app.cost import energy_cost

def test_energy_cost_standard():
    assert energy_cost(100, 0.15) == 15.0

def test_energy_cost_zero():
    assert energy_cost(0, 0.15) == 0.0

def test_energy_cost_decimal():
    assert energy_cost(125.5, 0.20) == 25.1

def test_energy_cost_random():
    assert energy_cost(250, 0.18) == 45.0

def test_energy_cost_rounding():
    assert energy_cost(333, 0.146) == 48.62