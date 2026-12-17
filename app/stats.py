def peak_month(readings, building):
        """
        Returns the month with the highest kwh for a given building.
        None, if the building has no readings.
        In case of more than one peak values, returns the first month found.
        """ 
        max_kwh = 0
        best_month = None
        building_readings = []
        
        for reading in readings:
            if reading["building"] == building:
                building_readings.append(reading)

        # If the building has no readings, return None
        if not building_readings:
            return None

        # Suppose that the first reading is the peak, then check the rest of the readings
        best_month = building_readings[0]["month"]
        max_kwh = building_readings[0]["kwh"]

        for reading in building_readings:
             if reading["kwh"] > max_kwh:
                max_kwh = reading["kwh"]
                best_month = reading["month"]  
        
        return best_month