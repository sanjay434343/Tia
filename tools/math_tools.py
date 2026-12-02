"""
Mathematics, calculation, scientific and unit conversion tools.
"""

import math
import statistics
from datetime import datetime, timedelta


def math_eval(expression: str) -> dict:
    """Evaluate a mathematical expression safely (e.g. '2**10 + 50*3')."""
    allowed_names = {
        k: v for k, v in math.__dict__.items() if not k.startswith("__")
    }
    allowed_names.update({"abs": abs, "round": round, "min": min, "max": max, "sum": sum})
    try:
        code = compile(expression, "<math_eval>", "eval")
        for name in code.co_names:
            if name not in allowed_names:
                return {"status": "error", "message": f"Operation '{name}' is not allowed."}
        result = eval(code, {"__builtins__": {}}, allowed_names)
        return {"status": "success", "expression": expression, "result": result, "message": str(result)}
    except Exception as e:
        return {"status": "error", "message": f"Calculation error: {str(e)}"}


def math_add(a: float, b: float) -> dict:
    """Add two numbers (a + b)."""
    return {"status": "success", "result": float(a) + float(b), "message": str(float(a) + float(b))}


def math_subtract(a: float, b: float) -> dict:
    """Subtract b from a (a - b)."""
    return {"status": "success", "result": float(a) - float(b), "message": str(float(a) - float(b))}


def math_multiply(a: float, b: float) -> dict:
    """Multiply two numbers (a * b)."""
    return {"status": "success", "result": float(a) * float(b), "message": str(float(a) * float(b))}


def math_divide(a: float, b: float) -> dict:
    """Divide a by b (a / b)."""
    if float(b) == 0:
        return {"status": "error", "message": "Division by zero."}
    return {"status": "success", "result": float(a) / float(b), "message": str(float(a) / float(b))}


def math_modulo(a: float, b: float) -> dict:
    """Remainder of a divided by b (a % b)."""
    if float(b) == 0:
        return {"status": "error", "message": "Modulo by zero."}
    return {"status": "success", "result": float(a) % float(b), "message": str(float(a) % float(b))}


def math_power(base: float, exponent: float) -> dict:
    """Compute base raised to power exponent (base ** exponent)."""
    return {"status": "success", "result": float(base) ** float(exponent), "message": str(float(base) ** float(exponent))}


def math_sqrt(n: float) -> dict:
    """Calculate square root of a number."""
    if float(n) < 0:
        return {"status": "error", "message": "Cannot calculate square root of negative number."}
    return {"status": "success", "result": math.sqrt(float(n)), "message": str(math.sqrt(float(n)))}


def math_cbrt(n: float) -> dict:
    """Calculate cube root of a number."""
    return {"status": "success", "result": math.cbrt(float(n)) if hasattr(math, "cbrt") else float(n)**(1/3), "message": str(float(n)**(1/3))}


def math_factorial(n: int) -> dict:
    """Calculate factorial of non-negative integer n."""
    val = int(n)
    if val < 0 or val > 1000:
        return {"status": "error", "message": "n must be between 0 and 1000."}
    return {"status": "success", "result": math.factorial(val), "message": str(math.factorial(val))}


def math_gcd(a: int, b: int) -> dict:
    """Calculate Greatest Common Divisor of a and b."""
    return {"status": "success", "result": math.gcd(int(a), int(b)), "message": str(math.gcd(int(a), int(b)))}


def math_lcm(a: int, b: int) -> dict:
    """Calculate Least Common Multiple of a and b."""
    return {"status": "success", "result": math.lcm(int(a), int(b)), "message": str(math.lcm(int(a), int(b)))}


def math_log(n: float, base: float = math.e) -> dict:
    """Calculate logarithm of n to given base (default natural log)."""
    if float(n) <= 0:
        return {"status": "error", "message": "n must be > 0"}
    return {"status": "success", "result": math.log(float(n), float(base)), "message": str(math.log(float(n), float(base)))}


def math_log10(n: float) -> dict:
    """Calculate base-10 logarithm of n."""
    if float(n) <= 0:
        return {"status": "error", "message": "n must be > 0"}
    return {"status": "success", "result": math.log10(float(n)), "message": str(math.log10(float(n)))}


def math_sin(degrees: float) -> dict:
    """Sine of angle in degrees."""
    rad = math.radians(float(degrees))
    return {"status": "success", "result": math.sin(rad), "message": str(math.sin(rad))}


def math_cos(degrees: float) -> dict:
    """Cosine of angle in degrees."""
    rad = math.radians(float(degrees))
    return {"status": "success", "result": math.cos(rad), "message": str(math.cos(rad))}


def math_tan(degrees: float) -> dict:
    """Tangent of angle in degrees."""
    rad = math.radians(float(degrees))
    return {"status": "success", "result": math.tan(rad), "message": str(math.tan(rad))}


def math_percentage(part: float, total: float) -> dict:
    """Calculate percentage (part / total * 100)."""
    if float(total) == 0:
        return {"status": "error", "message": "Total cannot be zero."}
    pct = (float(part) / float(total)) * 100
    return {"status": "success", "percentage": pct, "message": f"{pct:.2f}%"}


def math_percentage_of(percentage: float, total: float) -> dict:
    """Calculate value given percentage of total."""
    val = (float(percentage) / 100.0) * float(total)
    return {"status": "success", "value": val, "message": str(val)}


def math_mean(numbers: list) -> dict:
    """Calculate arithmetic mean of a list of numbers."""
    if not numbers:
        return {"status": "error", "message": "List is empty"}
    nums = [float(x) for x in numbers]
    m = statistics.mean(nums)
    return {"status": "success", "mean": m, "message": str(m)}


def math_median(numbers: list) -> dict:
    """Calculate median of a list of numbers."""
    if not numbers:
        return {"status": "error", "message": "List is empty"}
    nums = [float(x) for x in numbers]
    m = statistics.median(nums)
    return {"status": "success", "median": m, "message": str(m)}


def math_stdev(numbers: list) -> dict:
    """Calculate standard deviation of a list of numbers."""
    if len(numbers) < 2:
        return {"status": "error", "message": "At least 2 numbers required"}
    nums = [float(x) for x in numbers]
    s = statistics.stdev(nums)
    return {"status": "success", "stdev": s, "message": str(s)}


# Conversions
def convert_celsius_to_fahrenheit(c: float) -> dict:
    """Convert temperature from Celsius to Fahrenheit."""
    f = (float(c) * 9/5) + 32
    return {"status": "success", "fahrenheit": f, "message": f"{f:.2f}°F"}


def convert_fahrenheit_to_celsius(f: float) -> dict:
    """Convert temperature from Fahrenheit to Celsius."""
    c = (float(f) - 32) * 5/9
    return {"status": "success", "celsius": c, "message": f"{c:.2f}°C"}


def convert_celsius_to_kelvin(c: float) -> dict:
    """Convert temperature from Celsius to Kelvin."""
    k = float(c) + 273.15
    return {"status": "success", "kelvin": k, "message": f"{k:.2f}K"}


def convert_km_to_miles(km: float) -> dict:
    """Convert kilometers to miles."""
    miles = float(km) * 0.621371
    return {"status": "success", "miles": miles, "message": f"{miles:.2f} miles"}


def convert_miles_to_km(miles: float) -> dict:
    """Convert miles to kilometers."""
    km = float(miles) * 1.60934
    return {"status": "success", "km": km, "message": f"{km:.2f} km"}


def convert_meters_to_feet(meters: float) -> dict:
    """Convert meters to feet."""
    feet = float(meters) * 3.28084
    return {"status": "success", "feet": feet, "message": f"{feet:.2f} ft"}


def convert_feet_to_meters(feet: float) -> dict:
    """Convert feet to meters."""
    m = float(feet) * 0.3048
    return {"status": "success", "meters": m, "message": f"{m:.2f} m"}


def convert_kg_to_pounds(kg: float) -> dict:
    """Convert kilograms to pounds (lbs)."""
    lbs = float(kg) * 2.20462
    return {"status": "success", "pounds": lbs, "message": f"{lbs:.2f} lbs"}


def convert_pounds_to_kg(lbs: float) -> dict:
    """Convert pounds (lbs) to kilograms."""
    kg = float(lbs) * 0.453592
    return {"status": "success", "kg": kg, "message": f"{kg:.2f} kg"}


def convert_bytes_to_human(bytes_count: int) -> dict:
    """Convert raw byte count into human readable string (KB, MB, GB, TB)."""
    b = int(bytes_count)
    for unit in ['B', 'KB', 'MB', 'GB', 'TB', 'PB']:
        if abs(b) < 1024.0:
            return {"status": "success", "formatted": f"{b:.2f} {unit}", "message": f"{b:.2f} {unit}"}
        b /= 1024.0
    return {"status": "success", "formatted": f"{b:.2f} EB", "message": f"{b:.2f} EB"}
