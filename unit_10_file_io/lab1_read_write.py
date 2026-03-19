# Unit 10 - Lab 1: File Read & Write
# =====================================
# Practice the core file I/O operations.
#
# Your program must do ALL of the following in order:
#
#   STEP 1 — Write a file
#     Write a file called "poem.txt" containing exactly these 5 lines:
#       Roses are red,
#       Violets are blue,
#       Python is awesome,
#       And so are you!
#       -- Anonymous
#
#   STEP 2 — Read all at once
#     Read "poem.txt" using .read() and print the entire content.
#     Print a separator: "---"
#
#   STEP 3 — Read line by line
#     Read "poem.txt" using a for loop over the file object.
#     Print each line stripped (no trailing newline).
#     Number each line: "1: Roses are red,"
#
#   STEP 4 — Append
#     Append two more lines to "poem.txt":
#       Written in Python 3
#       Goodbye!
#     Then read and print the full updated file.
#
#   STEP 5 — Count
#     Read the file and print:
#       "Total lines: <n>"
#       "Total characters: <n>"   (including newlines)
#       "Longest line: <line>"    (stripped, the longest by character count)
#
# Constraints:
#   - Use with open(...) for every file operation
#   - Use "w", "a", and "r" modes
#   - Use .read(), iteration, and .readlines() across the different steps
#   - Handle FileNotFoundError with try/except for any read

