# Unit 7 - Challenge Lab: Mini Statistics Library
# ==================================================
# Build a statistics module as a collection of functions.
# Builds on: lists (Unit 4), loops (Unit 5), control flow (Unit 3).
# Do NOT use the statistics standard library — implement everything manually.
#
# Implement ALL of the following functions:
#
#   1. mean(data)
#      Returns the arithmetic mean (average) of a list of numbers.
#
#   2. median(data)
#      Returns the median of a list.
#      - Sort a copy of the list first (do not mutate original)
#      - If even length: average of the two middle values
#      - If odd length: the middle value
#
#   3. mode(data)
#      Returns the value that appears most often.
#      If there's a tie, return the smallest tied value.
#
#   4. variance(data)
#      Returns the population variance:
#      variance = sum((x - mean)^2 for each x) / len(data)
#
#   5. std_dev(data)
#      Returns the population standard deviation.
#      Calls variance() internally.
#      Use ** 0.5 to compute square root (no math import needed).
#
#   6. summary(data)
#      Calls all 5 functions above and prints a formatted summary:
#        --- Summary ---
#        Count   : 8
#        Mean    : 14.25
#        Median  : 13.5
#        Mode    : 10
#        Variance: 18.44
#        Std Dev : 4.29
#
# Test your library with this dataset:
#   data = [10, 20, 10, 15, 30, 10, 5, 12]
#
# Then test edge cases:
#   - mean([5])        → 5.0
#   - median([1,2,3,4]) → 2.5
#   - mode([1,1,2,2,3]) → 1  (tie → smallest)
#
# Constraints:
#   - No imports except built-ins
#   - Every function must have a return statement
#   - std_dev must call variance()
#   - summary() must call mean(), median(), mode(), variance(), std_dev()
#   - Round all printed values to 2 decimal places

