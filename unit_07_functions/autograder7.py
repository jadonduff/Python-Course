"""
autograder7.py  —  Unit 7: Functions
Run with:  python autograder7.py
"""
import subprocess, sys, importlib.util, os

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

def try_import(path):
    """Attempt to import a student file as a module."""
    try:
        spec = importlib.util.spec_from_file_location("student", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    except Exception as e:
        return None

def func_check(label, fn, args, expected):
    """Call a student function and check the return value."""
    try:
        got = fn(*args)
        if str(got).lower() == str(expected).lower() or got == expected:
            results.append((PASS, label, ""))
        else:
            results.append((FAIL, label, f"Expected {expected!r}, got {got!r}"))
    except Exception as e:
        results.append((FAIL, label, f"Error: {e}"))

# ── Lab 1 ──────────────────────────────────────────────────────────────────
print("\n── Lab 1: Function Toolkit ──")
out = run("lab1_function_toolkit.py")
check("greet output",              out, "hello, world!")
check("is_even True",              out, "true")
check("is_even False",             out, "false")
check("clamp 150→100",             out, "100")
check("clamp -5→0",                out, "0")
check("clamp 50→50",               out, "50")
check("celsius 100→212",           out, "212")
check("celsius 0→32",              out, "32.0")
check("repeat hi hi hi",           out, "hi hi hi")
check("repeat ha-ha-ha",           out, "ha-ha-ha")

# Try importing for direct function tests
mod = try_import("lab1_function_toolkit.py")
if mod:
    if hasattr(mod, "greet"):
        func_check("greet('Python')", mod.greet, ("Python",), "Hello, Python!")
    if hasattr(mod, "is_even"):
        func_check("is_even(0) → True",  mod.is_even, (0,), True)
        func_check("is_even(3) → False", mod.is_even, (3,), False)
    if hasattr(mod, "clamp"):
        func_check("clamp(50,0,100)→50",  mod.clamp, (50, 0, 100), 50)
        func_check("clamp(-1,0,100)→0",   mod.clamp, (-1, 0, 100), 0)
        func_check("clamp(200,0,100)→100",mod.clamp, (200, 0, 100), 100)
    if hasattr(mod, "repeat_string"):
        func_check("repeat_string default sep", mod.repeat_string, ("yo", 2), "yo yo")
        func_check("repeat_string custom sep",  mod.repeat_string, ("yo", 2, "."), "yo.yo")

# ── Lab 2 ──────────────────────────────────────────────────────────────────
print("\n── Lab 2: Scope & Helpers ──")
out = run("lab2_scope_helpers.py")
check("apply_tax 100 → 108",       out, "108")
check("apply_tax after change → 115", out, "115")
check("TAX_RATE changed to 0.15",  out, "0.15")
check("Alice → A",                 out, "alice", "a")
check("Bob → C",                   out, "bob", "c")
check("Carol clamped → F",         out, "carol", "f")
check("Dave clamped → A",          out, "dave", "a")

mod2 = try_import("lab2_scope_helpers.py")
if mod2:
    if hasattr(mod2, "clamp_score"):
        func_check("clamp_score(-5)→0",   mod2.clamp_score, (-5,), 0)
        func_check("clamp_score(110)→100",mod2.clamp_score, (110,), 100)
        func_check("clamp_score(75)→75",  mod2.clamp_score, (75,), 75)
    if hasattr(mod2, "letter_grade"):
        func_check("letter_grade(95)→A",  mod2.letter_grade, (95,), "A")
        func_check("letter_grade(85)→B",  mod2.letter_grade, (85,), "B")
        func_check("letter_grade(55)→F",  mod2.letter_grade, (55,), "F")

# ── Lab 3 Challenge ────────────────────────────────────────────────────────
print("\n── Lab 3 Challenge: Statistics ──")
out = run("lab3_challenge_statistics.py")
check("Count 8",           out, "count", "8")
check("Mean 14.25",        out, "14.25")
check("Median 13.5",       out, "13.5")
check("Mode 10",           out, "mode", "10")
check("Std dev shown",     out, "std")
check("Edge mean([5])=5",  out, "5")
check("Edge median 2.5",   out, "2.5")
check("Edge mode tie→1",   out, "1")

mod3 = try_import("lab3_challenge_statistics.py")
if mod3:
    data = [10, 20, 10, 15, 30, 10, 5, 12]
    if hasattr(mod3, "mean"):
        func_check("mean correctness", mod3.mean, (data,), 14.25)
    if hasattr(mod3, "median"):
        func_check("median even list", mod3.median, ([1,2,3,4],), 2.5)
        func_check("median odd list",  mod3.median, ([1,2,3],), 2)
    if hasattr(mod3, "mode"):
        func_check("mode tie → smallest", mod3.mode, ([1,1,2,2,3],), 1)
    if hasattr(mod3, "std_dev"):
        import math
        got_sd = mod3.std_dev(data) if mod3 else None
        if got_sd is not None:
            close = abs(got_sd - 4.2897) < 0.01
            results.append((PASS if close else FAIL, "std_dev within 0.01 tolerance",
                            f"got {got_sd:.4f}"))

# ── Summary ────────────────────────────────────────────────────────────────
print("\n" + "="*55)
print(f"{'UNIT 7 RESULTS':^55}")
print("="*55)
passed = sum(1 for r in results if r[0] == PASS)
for status, label, detail in results:
    print(f"{status}  {label}")
    if status == FAIL and detail:
        print(f"      {detail}")
print("-"*55)
print(f"  {passed}/{len(results)} checks passed")
print("="*55)
