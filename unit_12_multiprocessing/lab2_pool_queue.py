# Unit 12 - Lab 2: Pool & Queue
# ================================
# Practice Pool.map() and Queue for inter-process communication.
# NOTE: Always use if __name__ == "__main__":
#
# PART A — Pool.map()
#   Write these two functions (must be at module level, not nested):
#
#   compute_factorial(n)
#     → Returns n! (factorial of n) using a loop (no math.factorial)
#     → Handles n=0 → returns 1
#
#   is_prime(n)
#     → Returns True if n is prime, False otherwise
#     → n < 2 → False
#
#   In your main block:
#     - Use Pool(4) to map compute_factorial over [0, 1, 5, 7, 10]
#       Print: "Factorials: [1, 1, 120, 5040, 3628800]"
#     - Use Pool(4) to map is_prime over range(2, 30)
#       Print all primes found: "Primes 2-29: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]"
#
# PART B — Queue producer/consumer
#   Write two functions:
#
#   producer(queue, items)
#     → For each item in items: queue.put(item), print "Produced: <item>"
#     → Put None at the end as a sentinel value to signal done
#
#   consumer(queue, results_list)
#     → Loop: get item from queue
#     → If item is None: break
#     → Append item.upper() to results_list (item is a string)
#     → Print "Consumed: <item>"
#
#   In your main block:
#     - Create a Queue and a Manager list for results
#     - Spawn producer with ["hello", "world", "python", "rocks"]
#     - Spawn consumer
#     - Join both
#     - Print: "Results: <results_list>"
#
# Constraints:
#   - ALL multiprocessing code in if __name__ == "__main__":
#   - Use Pool as a context manager (with Pool(4) as p:)
#   - producer and consumer must be module-level functions
#   - Use Manager().list() for shared results

