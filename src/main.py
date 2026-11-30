import json

def check_alignment(widgets: dict) -> bool:
    """Check if all widgets are aligned to sub-pixel precision."""
    return all(abs(widget['x'] % 1) < 0.01 and abs(widget['y'] % 1) < 0.01 for widget in widgets.values())

def detect_shifts(widgets: dict, previous_widgets: dict) -> dict:
    """Detect shifts between current and previous widget positions."""
    shifts = {}
    for widget_id, widget in widgets.items():
        if widget_id in previous_widgets:
            prev_widget = previous_widgets[widget_id]
            shifts[widget_id] = {'x': widget['x'] - prev_widget['x'], 'y': widget['y'] - prev_widget['y']}
    return shifts

def flag_shifts(shifts: dict) -> dict:
    """Flag widgets with significant shifts."""
    flagged = {}
    for widget_id, shift in shifts.items():
        if abs(shift['x']) > 0.1 or abs(shift['y']) > 0.1:
            flagged[widget_id] = shift
    return flagged

def demo() -> dict:
    """Run the alignment checker on sample data."""
    current_widgets = {
        'icon1': {'x': 10.01, 'y': 20.02},
        'icon2': {'x': 30.03, 'y': 40.04}
    }
    previous_widgets = {
        'icon1': {'x': 10.00, 'y': 20.00},
        'icon2': {'x': 30.00, 'y': 40.00}
    }
    alignment = check_alignment(current_widgets)
    shifts = detect_shifts(current_widgets, previous_widgets)
    flagged_shifts = flag_shifts(shifts)
    return {
        'alignment': alignment,
        'shifts': shifts,
        'flagged_shifts': flagged_shifts
    }

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
