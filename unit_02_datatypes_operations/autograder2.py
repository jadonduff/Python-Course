"""
autograder2.py  —  Unit 2: Datatypes and Operations
Run with:  python autograder2.py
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
        results.append((FAIL, label, f"Missing: {missing}\nOutput: {got!r}"))

# ── Lab 1 ──────────────────────────────────────────────────────────────────
print("\n── Lab 1: Calculator ──")
out = run("lab1_calculator.py", "10\n3\n")
check("Addition label",        out, "addition")
check("10+3=13",               out, "13")
check("Subtraction label",     out, "subtraction")
check("10-3=7",                out, "7")
check("Multiplication label",  out, "multiplication")
check("10*3=30",               out, "30")
check("Division label",        out, "division")
check("10/3 approx",           out, "3.3")
check("Floor division label",  out, "floor")
check("10//3=3",               out, "3")
check("Modulo label",          out, "modulo")
check("10%3=1",                out, "1")
check("Power label",           out, "power")
check("10**3=1000",            out, "1000")

out2 = run("lab1_calculator.py", "9\n3\n")
check("9/3=3.0",               out2, "3.0")

# ── Lab 2 ──────────────────────────────────────────────────────────────────
print("\n── Lab 2: Type Inspector ──")
out = run("lab2_type_inspector.py")
check("int shown",           out, "int")
check("float shown",         out, "float")
check("str shown",           out, "str")
check("bool shown",          out, "bool")
check("42 shown",            out, "42")
check("3.14 shown",          out, "3.14")
check("hello shown",         out, "hello")
check("True shown",          out, "True")
check("float→int 3",         out, "3")
check("int→float 42.0",      out, "42.0")
check("str→int 99",          out, "99")
check("bool(0)→False",       out, "False")
check("bool(42)→True",       out, "True")

# ── Lab 3 Challenge ────────────────────────────────────────────────────────
print("\n── Lab 3 Challenge: Unit Converter ──")
out = run("lab3_challenge_converter.py")
check("DISTANCE header",      out, "distance")
check("Miles conversion",     out, "62.1371")
check("Meters conversion",    out, "100000")
check("Feet conversion",      out, "3280.84")
check("TEMPERATURE header",   out, "temperature")
check("212°F result",         out, "212")
check("Kelvin result",        out, "373.15")
check("DATA SIZE header",     out, "data")
check("1024 MB result",       out, "1024")
check("Bytes result",         out, "1073741824")

# ── Summary ────────────────────────────────────────────────────────────────
print("\n" + "="*55)
print(f"{'UNIT 2 RESULTS':^55}")
print("="*55)
passed = sum(1 for r in results if r[0] == PASS)
for status, label, detail in results:
    print(f"{status}  {label}")
    if status == FAIL and detail:
        print(f"      {detail}")
print("-"*55)
print(f"  {passed}/{len(results)} checks passed")
print("="*55)
