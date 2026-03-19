"""
autograder4.py  —  Unit 4: Lists
Run with:  python autograder4.py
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

# ── Lab 1 ──────────────────────────────────────────────────────────────────
print("\n── Lab 1: List Analyst ──")
out = run("lab1_list_analyst.py")
check("Length = 12",             out, "12")
check("First element = 4",       out, "4")
check("Last element = 42",       out, "42")
check("Slice [2:6] has 8,23,42", out, "8", "23", "42", "16")
check("99 not in list → False",  out, "false")
check("42 in list → True",       out, "true")
check("Sorted ascending",        out, "4, 4, 8, 8, 15, 15, 16, 16, 23, 23, 42, 42")
check("Sorted descending",       out, "42, 42, 23, 23, 16, 16, 15, 15, 8, 8, 4, 4")

# ── Lab 2 ──────────────────────────────────────────────────────────────────
print("\n── Lab 2: Shopping Cart ──")
out = run("lab2_shopping_cart.py")
check("apple in cart",           out, "apple")
check("banana appears then gone",out, "banana")
check("eggs at index 1",         out, "eggs")
check("Removed last item",       out, "removed")
check("milk in cart True",       out, "milk in cart: true")
check("juice in combined",       out, "juice")
check("yogurt in combined",      out, "yogurt")

# ── Lab 3 Challenge ────────────────────────────────────────────────────────
print("\n── Lab 3 Challenge: Gradebook ──")
out = run("lab3_challenge_gradebook.py")
check("Top student Carol 95",    out, "carol", "95")
check("Lowest Dave 61",          out, "dave", "61")
check("Class average 80.2",      out, "80.2")
check("Ranked: Carol first",     out, "carol")
check("Alice above average",     out, "alice")
check("Carol above average",     out, "carol")
check("Eve above average",       out, "eve")
check("Bob NOT above average",   out.lower().replace("above average", "~above~"), )
# Check Bob does NOT appear in above-average section:
above_section = ""
for line in out.split("\n"):
    if "above" in line.lower():
        above_section += line.lower()
bob_not_above = "bob" not in above_section
results.append((PASS if bob_not_above else FAIL, "Bob not above average", ""))
check("Frank appended",          out, "frank", "77")

# ── Summary ────────────────────────────────────────────────────────────────
print("\n" + "="*55)
print(f"{'UNIT 4 RESULTS':^55}")
print("="*55)
passed = sum(1 for r in results if r[0] == PASS)
for status, label, detail in results:
    print(f"{status}  {label}")
    if status == FAIL and detail:
        print(f"      {detail}")
print("-"*55)
print(f"  {passed}/{len(results)} checks passed")
print("="*55)
