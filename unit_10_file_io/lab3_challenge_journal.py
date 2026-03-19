# Unit 10 - Challenge Lab: Personal Journal
# ===========================================
# Build a persistent journal that reads and writes entries to a file.
# Builds on: functions (Unit 7), exceptions (Unit 8), datetime (Unit 9),
#             loops (Unit 5), dicts (Unit 6).
#
# The journal stores entries in a file called "journal.txt".
# Each entry is stored as one line in this exact format:
#   [YYYY-MM-DD HH:MM] <entry text>
#
# Write these functions:
#
#   1. add_entry(text, filename="journal.txt")
#      - Gets the current datetime, formats it as [YYYY-MM-DD HH:MM]
#      - Appends one line to the file: "[timestamp] text\n"
#      - Prints: "Entry added."
#
#   2. read_entries(filename="journal.txt")
#      - Reads and returns all lines from the file as a list of strings
#      - If the file doesn't exist, returns an empty list (use try/except)
#
#   3. display_entries(filename="journal.txt")
#      - Calls read_entries()
#      - If no entries: prints "No journal entries yet."
#      - Otherwise prints each entry numbered:
#          1: [2024-03-15 09:30] Learned about file I/O today.
#          2: [2024-03-16 14:22] Built a journal in Python!
#
#   4. search_entries(keyword, filename="journal.txt")
#      - Calls read_entries()
#      - Returns a list of entries that contain keyword (case-insensitive)
#      - Prints how many matches found: "Found <n> matching entries:"
#      - Prints each matching entry
#
#   5. entry_count(filename="journal.txt")
#      - Returns the number of entries in the journal
#
#   6. clear_journal(filename="journal.txt")
#      - Overwrites the file with empty content
#      - Prints: "Journal cleared."
#
# Demonstrate the full workflow in order:
#   a. clear_journal()
#   b. add_entry("Started learning Python today.")
#   c. add_entry("Finished the loops unit — for and while!")
#   d. add_entry("File I/O is really powerful.")
#   e. add_entry("Python makes file reading easy.")
#   f. display_entries()
#   g. search_entries("python")
#   h. search_entries("loops")
#   i. print(f"Total entries: {entry_count()}")
#
# Constraints:
#   - Use append mode "a" for add_entry
#   - Use try/except FileNotFoundError in read_entries
#   - Use datetime.now() for timestamps
#   - All functions must use the filename parameter (no hardcoded paths inside)

