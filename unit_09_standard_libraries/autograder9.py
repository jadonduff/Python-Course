"""
autograder9.py  —  Unit 9: Standard Libraries
Run with:  python autograder9.py
"""
import subprocess, sys, importlib.util

PASS = "✅ PASS"
FAIL = "❌ FAIL"
results = []

def run(script, stdin_text=""):
    try:
        r = subprocess.run(
            [sys.executable, script],
            input=stdin_text, capture_output=True, text=True, timeout=20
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
    try:
        spec = importlib.util.spec_from_file_location("student", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    except Exception:
        return None

def func_check(label, fn, args, expected, tolerance=None):
    try:
        got = fn(*args)
        if tolerance is not None:
            ok = abs(got - expected) <= tolerance
        else:
            ok = (got == expected)
        results.append((PASS if ok else FAIL, label, f"Expected {expected!r}, got {got!r}"))
    except Exception as e:
        results.append((FAIL, label, f"Error: {e}"))

# ── Lab 1 ──────────────────────────────────────────────────────────────────
print("\n── Lab 1: Library Showcase ──")
out = run("lab1_library_showcase.py")
check("random ints shown",       out, "random")
check("rock/paper/scissors",     out, "computer chose")
check("shuffled list",           out, "shuffle")
check("random float",            out, "0.")
check("today date YYYY-MM",      out, "2026")   # current year
check("day of week",             out, "thursday")
check("days until year end",     out, "days until year end")
check("sum computed",            out, "sum")
check("time elapsed",            out, "elapsed")
check("python version",          out, "3.")
check("platform shown",          out, "platform")
check("cwd shown",               out, "/")
check("file count shown",        out, "files")

# ── Lab 2 ──────────────────────────────────────────────────────────────────
print("\n── Lab 2: Date & Random Tools ──")
out = run("lab2_date_random_tools.py")
check("days_between 365",        out, "365")
check("leap year 2000 True",     out, "true")
check("leap year 1900 False",    out, "false")
check("leap year 2024 True",     out, "true")
check("format_date shows month", out, "july")
check("password 12 chars shown", out, "password")
check("dice rolled label",       out, "rolled")
check("dice total label",        out, "total")

mod = try_import("lab2_date_random_tools.py")
if mod:
    if hasattr(mod, "days_between"):
        func_check("days_between 2024-01-01 to 2024-12-31 = 365",
                   mod.days_between, ("2024-01-01", "2024-12-31"), 365)
        func_check("days_between same day = 0",
                   mod.days_between, ("2024-06-01", "2024-06-01"), 0)
    if hasattr(mod, "is_leap_year"):
        func_check("is_leap_year(2000) True",  mod.is_leap_year, (2000,), True)
        func_check("is_leap_year(1900) False", mod.is_leap_year, (1900,), False)
        func_check("is_leap_year(2024) True",  mod.is_leap_year, (2024,), True)
        func_check("is_leap_year(2023) False", mod.is_leap_year, (2023,), False)
    if hasattr(mod, "random_password"):
        pwd = mod.random_password(12)
        results.append((PASS if len(pwd) == 12 else FAIL,
                        "random_password length=12", f"got length {len(pwd)}"))
        pwd8 = mod.random_password(8)
        results.append((PASS if len(pwd8) == 8 else FAIL,
                        "random_password length=8", f"got length {len(pwd8)}"))

# ── Lab 3 Challenge ────────────────────────────────────────────────────────
print("\n── Lab 3 Challenge: Benchmarker ──")
out = run("lab3_challenge_benchmarker.py")
check("Python version shown",    out, "python")
check("Platform shown",          out, "platform")
check("CWD shown",               out, "cwd")
check("benchmark runs shown",    out, "runs")
check("min time shown",          out, "min")
check("max time shown",          out, "max")
check("avg time shown",          out, "avg")
check("sum_loop benchmarked",    out, "sum_loop")
check("sum_formula benchmarked", out, "sum_formula")
check("sort_random benchmarked", out, "sort_random")
check("faster comparison",       out, "faster")
check("factor shown (x)",        out, "x faster")

# ── Summary ────────────────────────────────────────────────────────────────
print("\n" + "="*55)
print(f"{'UNIT 9 RESULTS':^55}")
print("="*55)
passed = sum(1 for r in results if r[0] == PASS)
for status, label, detail in results:
    print(f"{status}  {label}")
    if status == FAIL and detail:
        print(f"      {detail}")
print("-"*55)
print(f"  {passed}/{len(results)} checks passed")
print("="*55)
