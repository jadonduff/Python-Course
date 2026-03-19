# Unit 3 - Challenge Lab: Tax & Tip Calculator
# ==============================================
# Build a receipt calculator that applies tiered tax + tip logic.
#
# Your program must:
#   1. Ask the user for:
#        - Subtotal (float)
#        - State (string: "CA", "TX", or "NY")
#        - Service quality: "poor", "good", or "excellent"
#
#   2. Apply the correct TAX RATE based on state:
#        CA → 9.5%
#        TX → 8.25%
#        NY → 8.875%
#        Any other state → 6.0%
#
#   3. Apply the correct TIP PERCENTAGE based on service:
#        poor      → 10%
#        good      → 18%
#        excellent → 25%
#        (tip is calculated on the subtotal, not the post-tax amount)
#
#   4. Print a receipt like this (values rounded to 2 decimal places):
#        ----- Receipt -----
#        Subtotal:  $<subtotal>
#        Tax (<X>%): $<tax_amount>
#        Tip (<Y>%): $<tip_amount>
#        Total:     $<total>
#        -------------------
#
# Constraints:
#   - Use if/elif/else for BOTH tax and tip logic
#   - Total = subtotal + tax + tip
#   - Must handle unknown states gracefully (default 6%)
#   - Must handle unknown service quality (default 18%)

