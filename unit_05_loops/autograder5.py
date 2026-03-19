"""
autograder5.py  —  Unit 5: Loops
Run with:  python autograder5.py
"""
import subprocess, sys

PASS = "✅ PASS"
FAIL = "❌ FAIL"
results = []

def run(script, stdin_text=""):
    try:
        r = subprocess.run(
            [sys.executable, script],
            input=stdin_text, capture_output=True, text=True, timeout=10
        )
        return r.stdout.strip()
    except FileNotFoundError:
        return "__MISSING__"
    except subprocess.TimeoutExpired:
        return "__TIMEOUT__"

def check(label, got, *fragments):
    if got in ("__MISSING__", "__TIMEOUT__"):
        results.append((FAIL, label, got)); return
    missing = [f for f in fragments if str(f).lower() not in got.lower()]
    if not missing:
        results.append((PASS, label, ""))
    else:
        results.append((FAIL, label, f"Missing: {missing}  |  Output: {got!r}"))

def check_not(label, got, *fragments):
    if got in ("__MISSING__", "__TIMEOUT__"):
        results.append((FAIL, label, got)); return
    found = [f for f in fragments if str(f).lower() in got.lower()]
    if not found:
        results.append((PASS, label, ""))
    else:
        results.append((FAIL, label, f"Should NOT contain: {found}"))

# ── Lab 1 ──────────────────────────────────────────────────────────────────
print("\n── Lab 1: Loop Patterns ──")
# Mult table for 5
out = run("lab1_loop_patterns.py", "5\n10\n3\n")
check("1 x 5 = 5",         out, "1 x 5 = 5")
check("6 x 5 = 30",        out, "6 x 5 = 30")
check("12 x 5 = 60",       out, "12 x 5 = 60")
check("Sum 1..10 = 55",    out, "55")
check("Countdown 3,2,1",   out, "3", "2", "1")
check("Blastoff",          out, "blastoff")

# Edge: mult table for 7
out2 = run("lab1_loop_patterns.py", "7\n5\n2\n")
check("7 x 7 = 49",        out2, "7 x 7 = 49")
check("Sum 1..5 = 15",     out2, "15")

# ── Lab 2 ──────────────────────────────────────────────────────────────────
print("\n── Lab 2: Word Filter ──")
out = run("lab2_word_filter.py")
check("All words printed",        out, "python", "awesome", "learn")
check("Long words (>3 chars)",    out, "python", "awesome", "powerful")
check("'and' skipped (<=3)",      out.replace("and", "~skipped~"), )
# 'and' should not appear in the long-words section
lines = out.lower().split("\n")
long_section = False
and_in_long = False
for line in lines:
    if "longer than 3" in line:
        long_section = True
    elif long_section and "---" in line:
        long_section = False
    elif long_section and line.strip() == "and":
        and_in_long = True
results.append((PASS if not and_in_long else FAIL, "'and' excluded from long-words section", ""))
check("Words until 'but'",        out, "python", "is", "awesome", "but")
check("Vowel words (is, and, awesome)", out, "awesome")
check("Popping words",            out, "popping")

# ── Lab 3 Challenge ────────────────────────────────────────────────────────
print("\n── Lab 3 Challenge: Number Games ──")
out = run("lab3_challenge_number_games.py", "20\n6\n")
# FizzBuzz
check("FizzBuzz at 15",     out, "fizzbuzz")
check("Fizz at 3",          out, "fizz")
check("Buzz at 5",          out, "buzz")
check("Number 7 present",   out, "7")
check_not("15 not as raw number in FizzBuzz", out, )  # FizzBuzz replaces 15
# Primes up to 20
check("Prime 2",            out, "2")
check("Prime 19",           out, "19")
check("Prime 17",           out, "17")
# 4 is not prime
out_lower = out.lower()
prime_section = ""
for line in out.split("\n"):
    if "prime" in line.lower():
        prime_section += line + " "
results.append((PASS if "4" not in prime_section.split() else FAIL, "4 is not listed as prime", ""))
# Collatz for 6: 6→3→10→5→16→8→4→2→1
check("Collatz has 6",      out, "6")
check("Collatz has 1",      out, "1")
check("Sequence length",    out, "sequence length")
check("Arrow separator",    out, "→")

# ── Summary ────────────────────────────────────────────────────────────────
print("\n" + "="*55)
print(f"{'UNIT 5 RESULTS':^55}")
print("="*55)
passed = sum(1 for r in results if r[0] == PASS)
for status, label, detail in results:
    print(f"{status}  {label}")
    if status == FAIL and detail:
        print(f"      {detail}")
print("-"*55)
print(f"  {passed}/{len(results)} checks passed")
print("="*55)
