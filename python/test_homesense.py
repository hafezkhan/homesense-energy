"""Tests for the HomeSense functions in homesense.py."""

# import the functions we want to test
from homesense import get_normal_range, get_energy_status, needs_attention, calculate_cost, get_recommendation

def test_get_normal_range():
    """Check that each device returns its correct normal range."""
    # known devices return their (min, max) range
    assert get_normal_range('LED Light') == '0.01,0.10'
    assert get_normal_range('Television') == '0.05,0.50'
    assert get_normal_range('Refrigerator') == '0.10,1.50'
    assert get_normal_range('Washing Machine') == '0.30,2.50'
    assert get_normal_range('Air Conditioner') == '0.50,5.00'
    # unknown device gives Invalid Device
    assert get_normal_range('Smartphone') == 'Invalid Device'


def test_energy_status_normal():
    """Check that usage within the normal limit gives 'Normal'."""
    # within the normal range is Normal
    assert get_energy_status('LED Light', 0.06) == 'Normal'
    # exactly the maximum is still Normal
    assert get_energy_status('LED Light', 0.10) == 'Normal'
    # zero is Normal because the device may be switched off
    assert get_energy_status('Television', 0) == 'Normal'


def test_energy_status_invalid():
    """Check that bad devices or negative usage give an invalid result."""
    # negative usage gives Invalid Input
    assert get_energy_status('Refrigerator', -5) == 'Invalid Input'
    # unknown device gives Invalid Device
    assert get_energy_status('Smartphone', 1) == 'Invalid Device'


def test_energy_status_high():
    """Check that usage above the maximum (up to double) gives 'High'."""
    # above the max (1.5) but not more than double (3.0)
    assert get_energy_status('Refrigerator', 2.20) == 'High'
    # exactly double the max is still High
    assert get_energy_status('Air Conditioner', 10) == 'High'


def test_energy_status_critical():
    """Check that usage more than double the maximum gives 'Critical'."""
    # more than double the max (5.00 x 2 = 10)
    assert get_energy_status('Air Conditioner', 12) == 'Critical'
    assert get_energy_status('Washing Machine', 5.01) == 'Critical'


def test_needs_attention_True():
    """Check that needs_attention returns True for High and Critical."""
    assert needs_attention('LED Light', 0.18) == True
    assert needs_attention('Air Conditioner', 12) == True


def test_needs_attention_False():
    """Check that needs_attention returns False for Normal and invalid readings."""
    assert needs_attention('Refrigerator', 0.80) == False
    assert needs_attention('Refrigerator', -5) == False
    assert needs_attention('Smartphone', 1) == False


def test_calculate_cost():
    """Check that calculate_cost returns the cost, or -1 for negative values."""
    # 10 units x 0.15 rate = 1.5
    assert calculate_cost(10, 0.15) == 1.5
    # negative usage or rate returns -1
    assert calculate_cost(-5, 0.15) == -1
    assert calculate_cost(5, -0.15) == -1


def test_get_recommendation():
    """Check that get_recommendation gives the right advice for each status."""
    assert get_recommendation('LED Light', 0.06, 'Normal') == 'No action needed'
    assert get_recommendation('Refrigerator', 2.2, 'High') == 'Refrigerator is using too much energy. Reduce usage soon.'
    assert get_recommendation('Air Conditioner', 12, 'Critical') == 'Urgent action required to reduce energy usage'
    assert get_recommendation('Refrigerator', -5, 'Invalid Input') == 'Invalid Input'
