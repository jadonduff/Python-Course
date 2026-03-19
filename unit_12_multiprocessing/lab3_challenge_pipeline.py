# Unit 12 - Challenge Lab: Parallel Data Pipeline
# ==================================================
# Build a multi-stage data processing pipeline using multiprocessing.
# Builds on: classes (Unit 11), file I/O (Unit 10), functions (Unit 7),
#             exceptions (Unit 8), statistics (Unit 7 challenge).
#
# PIPELINE OVERVIEW:
#   Stage 1 (Generator)  → produces raw numbers, puts them in Queue 1
#   Stage 2 (Processor)  → reads from Queue 1, transforms, puts in Queue 2
#   Stage 3 (Aggregator) → reads from Queue 2, collects results
#   Main    (Reporter)   → prints final stats and writes to file
#
# ── FUNCTIONS TO WRITE ──
#
# Stage 1: generator(out_q, n=50)
#   - Generates n random integers between 1 and 100
#   - Puts each into out_q
#   - Puts None sentinel when done
#   - Prints "Generator: produced <n> numbers"
#
# Stage 2: processor(in_q, out_q)
#   - Gets items from in_q until it receives None
#   - For each number x, puts a dict into out_q:
#       {"original": x, "squared": x**2, "is_even": x % 2 == 0}
#   - Forwards None to out_q when done
#   - Prints "Processor: processed <count> items"
#
# Stage 3: aggregator(in_q, results)
#   - Gets dicts from in_q until it receives None
#   - Appends each dict to results (Manager list)
#   - Prints "Aggregator: collected <count> results"
#
# ── MAIN PIPELINE ──
# Write: run_pipeline(n=50)
#   - Create two Queues (q1, q2) and a Manager list
#   - Spawn and start all 3 stage processes
#   - Join all 3
#   - Return the results list
#
# ── REPORTER ──
# Write: report(results, filename="pipeline_report.txt")
#   Computes and BOTH prints and writes to file:
#     === Pipeline Report ===
#     Total numbers    : 50
#     Even numbers     : <n>
#     Odd numbers      : <n>
#     Min original     : <n>
#     Max original     : <n>
#     Mean original    : <f>
#     Mean squared     : <f>
#     Top 5 squared    : [<list of 5 largest squared values>]
#
# ── POOL BONUS ──
# After the pipeline, use Pool to compute is_prime(x) for every
# original number in results. Print:
#   "Prime originals: [<list of primes found>]"
#
# Demonstrate by running:
#   if __name__ == "__main__":
#       results = run_pipeline(50)
#       report(results)
#
# Constraints:
#   - All 3 pipeline stages must run as separate Processes
#   - Use Manager().list() for shared results
#   - Use None sentinels to signal pipeline stages to stop
#   - Pool must be used for the bonus prime check
#   - Report must write to a file AND print to stdout

