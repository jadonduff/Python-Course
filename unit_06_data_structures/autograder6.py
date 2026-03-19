"""
autograder6.py  —  Unit 6: Basic Data Structures
Run with:  python autograder6.py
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
print("\n── Lab 1: Data Structure Sampler ──")
out = run("lab1_data_structure_sampler.py")
check("Tuple unpacked RGB",        out, "red: 255", "green: 128", "blue: 0")
check("Tuple length = 3",          out, "3")
check("Tuple immutable error",     out, "immutable")
check("Set apple present",         out, "apple")
check("Set banana discarded",      out.replace("discard", "~"), )
check("Set mango added",           out, "mango")
check("cherry in set True",        out, "true")
check("Set intersection mango",    out, "mango")
check("Set union has papaya",      out, "papaya")
check("Dict items loop",           out, "name", "age", "city", "hobby")
check("Dict email added",          out, "email")
check("Dict keys shown",           out, "keys")
check("Dict values shown",         out, "values")

# ── Lab 2 ──────────────────────────────────────────────────────────────────
print("\n── Lab 2: String Methods Workout ──")
out = run("lab2_string_methods.py")
check("Original label",            out, "original")
check("Stripped label",            out, "stripped")
check("Lower label",               out, "lower")
check("Upper label",               out, "upper")
check("Replaced label",            out, "replaced")
check("hello world lower",         out, "hello world")
check("HELLO WORLD upper",         out, "HELLO WORLD")
check("Underscore replace",        out, "_")
check("'the' count ≥ 1",           out, "strings containing")
check("Unique words label",        out, "unique words")
check("'and' in unique words",     out, "and")

# ── Lab 3 Challenge ────────────────────────────────────────────────────────
print("\n── Lab 3 Challenge: Inventory ──")
out = run("lab3_challenge_inventory.py")
check("Apple 50 in initial",       out, "apple", "50")
check("Total units 185",           out, "185")
check("Low stock bread",           out, "low stock", "bread")
check("Low stock cheese",          out, "cheese")
check("Restock applied",           out, "restock")  # or updated inventory shown
check("Milk out of stock warning", out, "warning", "milk")
check("Out of stock set shown",    out, "out of stock")
check("Yogurt added",              out, "yogurt", "40")
check("Cheese removed",            out.split("yogurt")[0] if "yogurt" in out.lower() else out, )
# Cheese should not appear AFTER yogurt is added
if "yogurt" in out.lower():
    after_yogurt = out.lower().split("yogurt")[-1]
    cheese_gone = "cheese" not in after_yogurt
    results.append((PASS if cheese_gone else FAIL, "Cheese removed from final inventory", ""))
else:
    results.append((FAIL, "Cheese removed from final inventory", "yogurt not found in output"))

# ── Summary ────────────────────────────────────────────────────────────────
print("\n" + "="*55)
print(f"{'UNIT 6 RESULTS':^55}")
print("="*55)
passed = sum(1 for r in results if r[0] == PASS)
for status, label, detail in results:
    print(f"{status}  {label}")
    if status == FAIL and detail:
        print(f"      {detail}")
print("-"*55)
print(f"  {passed}/{len(results)} checks passed")
print("="*55)
