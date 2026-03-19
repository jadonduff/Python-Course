# Unit 2 - Challenge Lab: Unit Converter
# =========================================
# Build a multi-unit converter. No input() for the menu — just use hardcoded
# test values and print all conversions.
#
# Your program must define a conversion for EACH of these (hardcoded values):
#
#   DISTANCE  (starting value: 100 kilometers)
#     → miles        (1 km = 0.621371 miles)
#     → meters       (1 km = 1000 m)
#     → feet         (1 km = 3280.84 feet)
#
#   TEMPERATURE  (starting value: 100 degrees Celsius)
#     → Fahrenheit   (F = C * 9/5 + 32)
#     → Kelvin       (K = C + 273.15)
#
#   DATA SIZE  (starting value: 1 gigabyte)
#     → megabytes    (1 GB = 1024 MB)
#     → kilobytes    (1 GB = 1024 * 1024 KB)
#     → bytes        (1 GB = 1024 ** 3 bytes)
#
# Output format for each:
#   100 km = 62.1371 miles
#   100 km = 100000 meters
#   ... etc.
#
# Requirements:
#   - Use the math library for at least one calculation (e.g., math.floor or math.ceil)
#   - Round all float results to 4 decimal places using round()
#   - Print a clear section header for each category (DISTANCE, TEMPERATURE, DATA SIZE)

