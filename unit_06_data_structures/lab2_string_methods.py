# Unit 6 - Lab 2: String Methods Workout
# =========================================
# Apply extra string methods to clean and transform data.
#
# Hardcode this messy data list:
#   data = [
#       "  HELLO WORLD  ",
#       "python is GREAT",
#       "  spaces everywhere   ",
#       "Replace ALL the cats with dogs",
#       "SHOUTING TEXT",
#       "  mixed CASE and spaces  ",
#   ]
#
# For EACH string in the list, print all of the following transformations,
# clearly labeled:
#   Original : <original>
#   Stripped : <stripped>
#   Lower    : <lower>
#   Upper    : <upper>
#   Replaced : <result of replacing the first space with an underscore>
#   Then print a separator line: "---"
#
# After processing all strings, also:
#   - Print the count of strings that contain the word "the" (case-insensitive)
#     Format: "Strings containing 'the': <n>"
#   - Build and print a new list of all unique words across ALL strings
#     (strip and lowercase each string first, then split)
#     Format: "Unique words: <sorted list>"
#
# Constraints:
#   - Use a for loop to iterate data
#   - Use .strip(), .lower(), .upper(), .replace() on each string
#   - Use a set to collect unique words, then convert to a sorted list

