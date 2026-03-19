# Unit 3 - Lab 2: Login Gate
# ============================
# Simulate a simple login system.
#
# Hardcode these credentials at the top of your file:
#   CORRECT_USERNAME = "admin"
#   CORRECT_PASSWORD = "python123"
#
# Your program must:
#   1. Ask the user for a username
#   2. Ask the user for a password
#   3. Apply ALL of these rules with if/elif/else:
#        - If username AND password are both correct → print "Access granted. Welcome, admin!"
#        - If username is correct but password is wrong → print "Wrong password."
#        - If username is wrong but password is correct → print "User not found."
#        - If both are wrong → print "Invalid credentials."
#   4. After the login attempt, also print:
#        - "Account locked." if the username was correct but password had fewer than 4 characters
#          (this check only applies when the password is wrong)
#
# Constraints:
#   - Use nested ifs (at least one nested if must be present)
#   - Use and/or in at least one condition

