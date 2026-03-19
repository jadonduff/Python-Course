# Unit 6 - Challenge Lab: Inventory System
# ==========================================
# Build a store inventory tracker using dictionaries and sets.
# Builds on: lists (Unit 4), loops (Unit 5), control flow (Unit 3).
#
# Hardcode this starting inventory (dict mapping item name → quantity):
#   inventory = {
#       "apple":  50,
#       "banana": 30,
#       "milk":   20,
#       "bread":  15,
#       "eggs":   60,
#       "cheese": 10,
#   }
#
# Your program must perform ALL of the following operations in order:
#
#   1. Print the full inventory, sorted alphabetically by item name.
#      Format per line: "  apple: 50 units"
#
#   2. Calculate and print total units across all items.
#      Format: "Total units in stock: 185"
#
#   3. Find and print items with fewer than 20 units (low stock).
#      Format: "Low stock: ['bread', 'cheese']"  (sorted)
#
#   4. Apply a 10% restock: add 10% of current quantity to each item (round to int).
#      Print the updated inventory.
#
#   5. A customer buys: {"apple": 5, "milk": 25, "bread": 3}
#      - Deduct each purchase from inventory.
#      - If a purchase would make quantity go below 0, set it to 0
#        and print: "Warning: <item> went out of stock!"
#      Print the inventory after purchases.
#
#   6. Create a set of items that are now at 0 quantity.
#      Print: "Out of stock: {<items>}"
#
#   7. Add a new item: "yogurt" with quantity 40.
#      Remove "cheese" from the inventory entirely.
#      Print the final inventory.
#
# Constraints:
#   - Use dict, set, and list all in this lab
#   - Use .items(), sorted(), loops throughout
#   - Use an if statement to detect and warn about out-of-stock

