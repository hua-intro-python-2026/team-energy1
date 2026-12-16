def usage_level(kwh):
    """Return the energy usage level. 
    The normal usage level is from 100 to below 200 kWh.
    Anything below 100 kWh is considered low usage.
    Anything from 200 kWh and above is considered high usage.
    """
    
    if kwh < 100:
        return "low"
    elif kwh < 200:
        return "normal"
    else:
        return "high"