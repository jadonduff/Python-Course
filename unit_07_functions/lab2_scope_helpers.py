# Unit 7 - Lab 2: Scope & Helpers
# ==================================
# Explore scope while building utility functions.
#
# PART A — Global vs Local scope
#   1. Create a global variable: TAX_RATE = 0.08
#   2. Write a function apply_tax(price) that:
#        - Reads the global TAX_RATE (do NOT pass it as a parameter)
#        - Returns price + (price * TAX_RATE), rounded to 2 decimal places
#   3. Write a function change_tax(new_rate) that:
#        - Uses the global keyword to modify TAX_RATE
#   4. Demonstrate:
#        - Print apply_tax(100)   → 108.0
#        - Call change_tax(0.15)
#        - Print apply_tax(100)   → 115.0
#        - Print TAX_RATE         → 0.15
#
# PART B — Helper function chain
#   Write these three functions that call each other:
#
#   5. clamp_score(score)
#      Clamps any integer to the range [0, 100].
#      (scores below 0 become 0; above 100 become 100)
#
#   6. letter_grade(score)
#      Calls clamp_score() first, then returns:
#        90-100 → "A", 80-89 → "B", 70-79 → "C",
#        60-69  → "D", below 60 → "F"
#
#   7. grade_report(name, score)
#      Calls letter_grade() and returns a formatted string:
#      "<name> scored <clamped_score> → Grade: <letter>"
#
#   Demonstrate grade_report for:
#     ("Alice", 95), ("Bob", 72), ("Carol", -5), ("Dave", 110)
#
# Constraints:
#   - Use the global keyword in change_tax
#   - letter_grade must call clamp_score
#   - grade_report must call letter_grade

