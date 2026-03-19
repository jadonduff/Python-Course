# Unit 7 - Lab 1: Function Toolkit
# ===================================
# Write the following five functions, then call each one to demonstrate it.
#
#   1. greet(name)
#      Returns: "Hello, <name>!"
#
#   2. is_even(n)
#      Returns True if n is even, False otherwise.
#
#   3. clamp(value, minimum, maximum)
#      Returns value if it's within [minimum, maximum],
#      returns minimum if value < minimum,
#      returns maximum if value > maximum.
#      Example: clamp(150, 0, 100) → 100
#
#   4. celsius_to_fahrenheit(c)
#      Returns the Fahrenheit equivalent (formula: F = c * 9/5 + 32)
#      Round result to 2 decimal places.
#
#   5. repeat_string(s, n, separator=" ")
#      Returns string s repeated n times, joined by separator.
#      Default separator is a single space.
#      Example: repeat_string("hi", 3) → "hi hi hi"
#      Example: repeat_string("ha", 3, "-") → "ha-ha-ha"
#
# After defining all functions, print demo calls for each one:
#   greet("World") → "Hello, World!"
#   is_even(4)     → True
#   is_even(7)     → False
#   clamp(150, 0, 100)  → 100
#   clamp(-5, 0, 100)   → 0
#   clamp(50, 0, 100)   → 50
#   celsius_to_fahrenheit(100) → 212.0
#   celsius_to_fahrenheit(0)   → 32.0
#   repeat_string("hi", 3)          → "hi hi hi"
#   repeat_string("ha", 3, "-")     → "ha-ha-ha"
#
# Constraints:
#   - Each must be a proper def function with a return statement
#   - repeat_string must use a default parameter value for separator

