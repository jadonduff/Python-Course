# Unit 10 - Lab 2: CSV Log Processor
# ======================================
# Read, process, and write structured text data (CSV-style).
# Builds on: lists (Unit 4), loops (Unit 5), functions (Unit 7).
#
# STEP 1 — Create the data file
#   Write a file called "sales.csv" with this exact content
#   (first line is a header):
#     name,units,price
#     Alice,10,25.00
#     Bob,3,89.99
#     Carol,7,15.50
#     Dave,12,5.00
#     Eve,2,199.99
#
# STEP 2 — Parse the file
#   Write a function: parse_csv(filename)
#     - Opens the file, skips the header row
#     - Returns a list of dicts, one per row:
#       [{"name": "Alice", "units": 10, "price": 25.00}, ...]
#     - units → int, price → float
#
# STEP 3 — Analyse
#   Write these functions (each takes the list of dicts):
#
#   total_revenue(records)
#     → sum of units * price for all records
#
#   top_seller(records)
#     → returns the dict with the highest total sale (units * price)
#
#   average_price(records)
#     → average price across all records (not weighted)
#
# STEP 4 — Write a summary report
#   Write a function: write_report(records, filename="report.txt")
#     Writes a human-readable report to filename:
#       === Sales Report ===
#       Alice:  10 units × $25.00 = $250.00
#       Bob:     3 units × $89.99 = $269.97
#       ...
#       ---
#       Total Revenue: $<total>
#       Top Seller: <name> ($<amount>)
#       Average Price: $<avg>
#
# STEP 5 — Run it all
#   Call all functions and print the report filename when done.
#   Also print the report contents to the screen.
#
# Constraints:
#   - Parse manually using .split(",") — no csv module
#   - Use with open() for all file ops
#   - write_report must write to a file AND print to screen

