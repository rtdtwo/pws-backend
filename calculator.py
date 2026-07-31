import math


def calculate_dew_point(temperature_c: float, rh_percent: float):
    """
    Computes the dew point using the Magnus-Tetens formula.

    Args:
        temperature_c (float): Current temperature in degrees Celsius.
        rh_percent (float): Relative humidity in percent (0-100).

    Returns:
        float: The dew point in degrees Celsius.
    """
    # Validate humidity input
    if not (0 <= rh_percent <= 100):
        raise ValueError("Humidity must be between 0 and 100 percent.")

    # Magnus-Tetens Constants
    # These are the standard constants for temperatures > 0°C
    a = 17.625
    b = 243.04

    # Step 1: Calculate the alpha (gamma) value
    # We use ln(RH/100) to get the natural log of the humidity ratio
    alpha = ((a * temperature_c) / (b + temperature_c)) + math.log(rh_percent / 100.0)

    # Step 2: Calculate dew point
    dew_point = (b * alpha) / (a - alpha)

    return round(dew_point, 2)


def fahrenheit_to_celsius(fahrenheit: float):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def celsius_to_fahrenheit(celsius: float):
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def calculate_heat_index(temperature_c: float, rh_percent: float):
    """
    Calculates the heat index based on the Rothfusz regression.

    Args:
        temperature_c (float): Temperature in degrees Celsius.
        rh_percent (float): Relative humidity in percent.

    Returns:
        float: The calculated heat index in degrees Celsius.
    """

    # NOAA Rothfusz regression requires Fahrenheit
    temp_f = celsius_to_fahrenheit(temperature_c)

    # 1. Compute the simple formula first
    # HI = 0.5 * {T + 61.0 + [(T-68.0)*1.2] + (RH*0.094)}
    hi_simple = 0.5 * (temp_f + 61.0 + (temp_f - 68.0) * 1.2 + (rh_percent * 0.094))

    # Average the simple formula result with the actual temperature
    hi_avg = (hi_simple + temp_f) / 2

    # 2. Check if the averaged heat index is 80 degrees F or higher
    if hi_avg >= 80:
        # Apply the Rothfusz regression equation
        # HI = -42.379 + 2.04901523*T + 10.14333127*RH - .22475541*T*RH - .00683783*T*T
        #       - .05481717*RH*RH + .00122874*T*T*RH + .00085282*T*RH*RH - .00000199*T*T*RH*RH
        hi = (
                -42.379
                + 2.04901523 * temp_f
                + 10.14333127 * rh_percent
                - 0.22475541 * temp_f * rh_percent
                - 0.00683783 * (temp_f ** 2)
                - 0.05481717 * (rh_percent ** 2)
                + 0.00122874 * (temp_f ** 2) * rh_percent
                + 0.00085282 * temp_f * (rh_percent ** 2)
                - 0.00000199 * (temp_f ** 2) * (rh_percent ** 2)
        )

        # 3. Apply adjustments based on specific conditions

        # Case A: RH < 13% and 80 <= T <= 112
        if rh_percent < 13 and 80 <= temp_f <= 112:
            adjustment = ((13 - rh_percent) / 4) * math.sqrt((17 - abs(temp_f - 95.0)) / 17)
            hi -= adjustment

        # Case B: RH > 85% and 80 <= T <= 87
        elif rh_percent > 85 and 80 <= temp_f <= 87:
            adjustment = ((rh_percent - 85) / 10) * ((87 - temp_f) / 5)
            hi += adjustment

        # Convert to Celsius before sending the result
        return fahrenheit_to_celsius(hi)

    else:
        # If hi_avg is below 80, the simple formula result (averaged) is the final value
        # Convert to Celsius before sending the result
        return fahrenheit_to_celsius(hi_avg)
