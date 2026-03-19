# Unit 9 - Challenge Lab: System Info & Benchmarker
# ====================================================
# Build a system info reporter and performance benchmarker.
# Builds on: functions (Unit 7), loops (Unit 5), exceptions (Unit 8).
#
# PART A — System Report
# Write a function: system_report()
#   Collect and print all of the following in a formatted report:
#     - Python version (sys.version_info → "Python X.Y.Z")
#     - Platform (sys.platform)
#     - Current working directory (os.getcwd())
#     - Number of files vs folders in cwd (os.listdir + os.path.isfile/isdir)
#     - Current date and time formatted as: "YYYY-MM-DD HH:MM:SS"
#     - Your script's own filename (os.path.basename(__file__))
#
# PART B — Benchmarker
# Write a function: benchmark(fn, *args, runs=5)
#   - Runs fn(*args) the given number of times
#   - Measures elapsed time for each run using time.time()
#   - After all runs, prints:
#       Function : <fn.__name__>
#       Runs     : 5
#       Min time : 0.000123s
#       Max time : 0.000456s
#       Avg time : 0.000234s
#   - Returns the average time as a float
#
# PART C — Benchmark these three functions:
#   1. sum_loop(n): sums 1..n using a for loop (no built-in sum)
#   2. sum_formula(n): returns n*(n+1)//2
#   3. sort_random(n): generates a list of n random ints and sorts it
#
#   Benchmark each with appropriate arguments:
#     benchmark(sum_loop, 100_000)
#     benchmark(sum_formula, 100_000)
#     benchmark(sort_random, 10_000)
#
# PART D — Comparison
# After all benchmarks, print which of sum_loop vs sum_formula was faster
# and by what factor (e.g. "sum_formula is 150.3x faster than sum_loop").
#
# Constraints:
#   - Use sys, os, time, random, datetime — at least 5 libraries total
#   - benchmark() must use *args
#   - factor comparison must be calculated programmatically (not hardcoded)

