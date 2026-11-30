import pytest
from src.main import check_alignment, detect_shifts, flag_shifts, demo

def test_check_alignment():
    widgets = {
        'icon1': {'x': 10.01, 'y': 20.02},
        'icon2': {'x': 30.03, 'y': 40.04}
    }
    assert check_alignment(widgets) == False

def test_detect_shifts():
    current_widgets = {
        'icon1': {'x': 10.01, 'y': 20.02},
        'icon2': {'x': 30.03, 'y': 40.04}
    }
    previous_widgets = {
        'icon1': {'x': 10.00, 'y': 20.00},
        'icon2': {'x': 30.00, 'y': 40.00}
    }
    expected_shifts = {
        'icon1': {'x': pytest.approx(0.01), 'y': pytest.approx(0.02)},
        'icon2': {'x': pytest.approx(0.03), 'y': pytest.approx(0.04)}
    }
    assert detect_shifts(current_widgets, previous_widgets) == expected_shifts

def test_flag_shifts():
    # Using actual values for input because pytest.approx doesn't work as a dictionary value comparison for equality
    shifts = {
        'icon1': {'x': 0.01, 'y': 0.02},
        'icon2': {'x': 0.03, 'y': 0.04}
    }
    expected_flagged_shifts = {}
    assert flag_shifts(shifts) == expected_flagged_shifts

def test_demo():
    result = demo()
    assert result['alignment'] == False
    assert result['flagged_shifts'] == {}
    expected_shifts = {
        'icon1': {'x': pytest.approx(0.01), 'y': pytest.approx(0.02)},
        'icon2': {'x': pytest.approx(0.03), 'y': pytest.approx(0.04)}
    }
    assert result['shifts'] == expected_shifts
