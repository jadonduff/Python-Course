# Unit 11 - Lab 1: Your First Classes
# ======================================
# Build two simple classes from scratch.
#
# CLASS 1 — Rectangle
#   Attributes (set in __init__): width, height
#
#   Methods:
#     area()        → returns width * height
#     perimeter()   → returns 2 * (width + height)
#     is_square()   → returns True if width == height
#     scale(factor) → multiplies both width and height by factor (modifies in place)
#     __str__()     → returns "Rectangle(width=<w>, height=<h>)"
#
#   Demonstrate:
#     r1 = Rectangle(5, 3)
#     print(r1)               → Rectangle(width=5, height=3)
#     print(r1.area())        → 15
#     print(r1.perimeter())   → 16
#     print(r1.is_square())   → False
#     r1.scale(2)
#     print(r1)               → Rectangle(width=10, height=6)
#
#     r2 = Rectangle(4, 4)
#     print(r2.is_square())   → True
#
# CLASS 2 — BankAccount
#   Attributes (set in __init__): owner (str), balance (float, default 0.0)
#
#   Methods:
#     deposit(amount)
#       → If amount <= 0: print "Deposit must be positive." and return
#       → Otherwise: add to balance, print "Deposited $<amount>. Balance: $<balance>"
#
#     withdraw(amount)
#       → If amount <= 0: print "Withdrawal must be positive." and return
#       → If amount > balance: print "Insufficient funds." and return
#       → Otherwise: deduct, print "Withdrew $<amount>. Balance: $<balance>"
#
#     __str__()
#       → returns "BankAccount(owner=<owner>, balance=$<balance>)"
#
#   Demonstrate:
#     acct = BankAccount("Alice", 100.0)
#     print(acct)
#     acct.deposit(50)
#     acct.withdraw(30)
#     acct.withdraw(500)   → Insufficient funds.
#     acct.deposit(-10)    → Deposit must be positive.
#     print(acct)
#
# Constraints:
#   - Both classes must have __init__ and __str__
#   - Use self throughout
#   - No global variables — all state lives in self

