def readings_for(readings, building):
    """Return a new list with the readings of a certain building.
    Return an empty list if there are no readings for the specific building.
    Keep the original order of the readings."""
    result = []
    for reading in readings:
        if reading["building"] == building:
            result.append(reading)
    return result