# Unit 8 - Challenge Lab: Robust Calculator
# ===========================================
# Build a fully error-safe calculator that combines exceptions AND match/case.
# Builds on: functions (Unit 7), control flow (Unit 3), datatypes (Unit 2).
#
# PART A — Core operation functions
# Write these five functions, each using try/except:
#
#   add(a, b), subtract(a, b), multiply(a, b)
#     → return the result; catch TypeError and return None
#
#   divide(a, b)
#     → return a / b; catch ZeroDivisionError AND TypeError; return None
#
#   power(a, b)
#     → return a ** b; catch (OverflowError, TypeError); return None
#
# PART B — Dispatcher
# Write: calculate(op, a, b)
#   Uses match/case on op (string) to call the correct function above:
#     "add" | "+"  → add(a, b)
#     "sub" | "-"  → subtract(a, b)
#     "mul" | "*"  → multiply(a, b)
#     "div" | "/"  → divide(a, b)
#     "pow" | "**" → power(a, b)
#     _            → print "Unknown operation" and return None
#
# PART C — Input loop
# Write: run_calculator()
#   Loop until user types "quit":
#     1. Ask: "Operation (+, -, *, /, **, quit): "
#     2. If not quit, ask for two numbers (use try/except to validate both)
#     3. Call calculate() and print: "<a> <op> <b> = <result>"
#        If result is None, print "Calculation failed."
#
# Run run_calculator() at the bottom of the file.
#
# Test inputs for autograder:
#   add / 10 / 5      → 15.0
#   div / 10 / 0      → error
#   pow / 2 / 10      → 1024.0
#   mul / abc / 3     → error (bad input)
#   quit
#
# Constraints:
#   - Every operation function must use try/except
#   - calculate() must use match/case with OR patterns
#   - run_calculator() must use while True + break on "quit"

