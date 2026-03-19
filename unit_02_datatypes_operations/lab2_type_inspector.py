# Unit 2 - Lab 2: Type Inspector
# =================================
# Write a program that:
#   1. Defines exactly these five variables (hardcoded, no input needed):
#        a = 42
#        b = 3.14
#        c = "hello"
#        d = True
#        e = "99"
#
#   2. For each variable, prints one line in this format:
#      <variable_name> = <value>  |  type: <type_name>
#      Example: a = 42  |  type: int
#
#   3. Then performs and prints ALL of these conversions:
#        int(b)    → label "float to int:"
#        float(a)  → label "int to float:"
#        str(a)    → label "int to str:"
#        int(e)    → label "str to int:"
#        bool(0)   → label "0 to bool:"
#        bool(a)   → label "42 to bool:"
#
# Constraints:
#   - Do NOT use input()
#   - Use type() and type(x).__name__ to get the type name as a string

