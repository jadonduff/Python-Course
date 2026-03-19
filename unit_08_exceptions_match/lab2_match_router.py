# Unit 8 - Lab 2: Match Command Router
# =======================================
# Build a command-line style router using match/case.
# (Requires Python 3.10+)
#
# Write a function: handle_command(command, arg=None)
#   Uses match/case to handle the following commands:
#
#   "hello"        → returns "Hello, World!"
#   "upper"        → returns arg.upper() if arg else "No argument given."
#   "lower"        → returns arg.lower() if arg else "No argument given."
#   "reverse"      → returns arg[::-1] if arg else "No argument given."
#   "length"       → returns f"Length: {len(arg)}" if arg else "No argument given."
#   "quit" | "exit"→ returns "Goodbye!"    ← use OR pattern in match
#   _              → returns f"Unknown command: '{command}'"
#
# Then write a main loop:
#   - Repeatedly ask: "Enter command (or 'quit'): "
#   - If the input contains a space, split it into command + arg
#     (e.g. "upper hello" → command="upper", arg="hello")
#   - Otherwise treat the whole input as the command with arg=None
#   - Pass to handle_command(), print the result
#   - If result is "Goodbye!", break the loop
#
# Demonstrate by running the loop with these inputs (via stdin for autograder):
#   hello
#   upper python
#   reverse abcde
#   length testing
#   unknown
#   quit
#
# Constraints:
#   - handle_command must use match/case
#   - The "quit"|"exit" case must use an OR match pattern
#   - The main loop must use while True + break

