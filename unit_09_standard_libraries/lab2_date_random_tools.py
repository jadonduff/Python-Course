# Unit 9 - Lab 2: Date & Random Tools
# ======================================
# Build utility functions using datetime and random.
#
# Write the following functions:
#
#   1. days_between(date_str1, date_str2)
#      - Accepts two date strings in "YYYY-MM-DD" format
#      - Returns the absolute number of days between them (int)
#      - Use datetime.strptime() to parse, then subtract the dates
#
#   2. is_leap_year(year)
#      - Returns True if year is a leap year, False otherwise
#      - A leap year is divisible by 4, EXCEPT centuries (divisible by 100)
#        are NOT leap years, UNLESS also divisible by 400
#      - Do NOT use any library for this — calculate with arithmetic
#
#   3. format_date(date_str, fmt)
#      - Accepts "YYYY-MM-DD" string and a strftime format string
#      - Returns the formatted date string
#      - Example: format_date("2024-03-15", "%B %d, %Y") → "March 15, 2024"
#
#   4. random_password(length=12)
#      - Generates a random password of given length
#      - Must include: uppercase, lowercase, digits, and symbols
#        Use these character pools:
#          import string
#          string.ascii_uppercase, string.ascii_lowercase,
#          string.digits, string.punctuation
#      - Guarantee at least one character from each pool
#      - Return the password as a string
#
#   5. dice_roller(n_dice=2, sides=6)
#      - Rolls n_dice dice each with `sides` sides
#      - Returns a list of results and the total
#      - Print: "Rolled: [3, 5]  Total: 8"
#
# Demonstrate each function:
#   days_between("2024-01-01", "2024-12-31") → 365
#   is_leap_year(2000) → True
#   is_leap_year(1900) → False
#   is_leap_year(2024) → True
#   format_date("2024-07-04", "%A, %B %d %Y")
#   random_password()  → print a 12-char password
#   random_password(8) → print an 8-char password
#   dice_roller()      → 2d6
#   dice_roller(3, 10) → 3d10
#
# Constraints:
#   - Use datetime.strptime and strftime
#   - Use random.choice or random.sample for passwords
#   - All functions must have return statements

