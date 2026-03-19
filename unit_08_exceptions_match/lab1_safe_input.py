# Unit 8 - Lab 1: Safe Input
# ============================
# Build robust input-collection functions using try/except.
#
# Write these four functions:
#
#   1. get_int(prompt)
#      - Prompts the user, attempts int(input(prompt))
#      - If ValueError: prints "Invalid — please enter a whole number."
#        and returns None
#      - Returns the integer on success
#
#   2. get_float(prompt)
#      - Same idea but converts to float
#      - On failure prints "Invalid — please enter a number."
#        and returns None
#
#   3. safe_divide(a, b)
#      - Returns a / b
#      - If b is 0: catches ZeroDivisionError, prints "Cannot divide by zero.",
#        returns None
#      - If either input is not a number: catches TypeError, prints "Both inputs must be numbers.",
#        returns None
#
#   4. safe_index(lst, i)
#      - Returns lst[i]
#      - Catches IndexError: prints "Index <i> out of range.", returns None
#      - Catches TypeError: prints "Index must be an integer.", returns None
#
# Demonstrate each function with at least two calls (one valid, one that triggers the except):
#   get_int("Enter an integer: ")      → call with input "42" and "hello"
#   get_float("Enter a float: ")       → call with "3.14" and "abc"
#   safe_divide(10, 2)                 → 5.0
#   safe_divide(10, 0)                 → error message
#   safe_index([1,2,3], 1)            → 2
#   safe_index([1,2,3], 99)           → error message
#
# Constraints:
#   - Every function must use try/except
#   - Return None on all error cases
#   - Use input() for get_int and get_float

