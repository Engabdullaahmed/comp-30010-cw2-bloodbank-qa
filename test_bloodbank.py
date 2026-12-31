import pytest
from bloodbank import select_units

TODAY = "2027-01-01"

def test_tc05_earliest_expiry_first():
    stock = [
        {"id": "U1", "group": "O-", "expiry": "2027-03-01", "screened": True},
        {"id": "U2", "group": "O-", "expiry": "2027-01-10", "screened": True},
    ]
    assert select_units(stock, "A+", 1, TODAY) == ["U2"]

def test_tc08_blocks_unscreened_unit():
    stock = [{"id": "U1", "group": "O-", "expiry": "2027-02-01", "screened": False}]
    assert select_units(stock, "O-", 1, TODAY) == []

def test_tc09_zero_qty_raises():
    with pytest.raises(ValueError):
        select_units([], "O-", 0, TODAY)

def test_tc10_negative_qty_raises():
    with pytest.raises(ValueError):
        select_units([], "O-", -2, TODAY)

def test_tc11_unknown_group_raises():
    with pytest.raises(ValueError):
        select_units([], "XX", 1, TODAY)
