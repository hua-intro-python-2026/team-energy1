def energy_cost(kwh, price_per_kwh):
    """
    Calculates the total energy cost based on kilowatt-hours (kWh) and price per kWh.

    Parameters:
    kwh (float): The amount of energy consumed in kilowatt-hours.
    price_per_kwh (float): The price per kilowatt-hour.

    Returns:
    float: The total energy cost.
    """
    return round((kwh * price_per_kwh), 2)