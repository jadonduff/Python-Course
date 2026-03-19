# Unit 12 - Lab 1: Basic Multiprocessing
# =========================================
# Explore Process creation and basic parallelism.
# NOTE: Always run multiprocessing code inside  if __name__ == "__main__":
#
# PART A — Spawn workers
#   Write a worker function: print_worker(worker_id, count)
#     - Prints "<worker_id>: working... <i>" for i in range(count)
#     - Prints "<worker_id>: done."
#
#   In your main block:
#     - Create 3 Process objects, each running print_worker
#       with ids "Worker-1", "Worker-2", "Worker-3" and count=3
#     - Start all 3
#     - Join all 3 (wait for them to finish)
#     - Print "All workers finished."
#
# PART B — Timing parallel vs sequential
#   Write a slow function: slow_square(n)
#     - Sleeps for 0.1 seconds (time.sleep(0.1))
#     - Prints f"Computed: {n}^2 = {n*n}"
#
#   In your main block:
#     - Time running slow_square(1..5) SEQUENTIALLY (for loop)
#       Print: "Sequential time: <t>s"
#     - Time running slow_square(1..5) in PARALLEL (5 Processes)
#       Print: "Parallel time: <t>s"
#     - Print which was faster and by how much
#
# Constraints:
#   - ALL multiprocessing code must be inside if __name__ == "__main__":
#   - Use time.time() for timing
#   - Use Process, .start(), and .join()
#   - Import: from multiprocessing import Process

