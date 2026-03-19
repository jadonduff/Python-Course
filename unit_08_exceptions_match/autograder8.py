"""
autograder8.py  —  Unit 8: Exceptions and Match
Run with:  python autograder8.py
"""
import subprocess, sys, importlib.util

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
    try:
        spec = importlib.util.spec_from_file_location("student", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    except Exception:
        return None

def func_check(label, fn, args, expected):
    try:
        got = fn(*args)
        ok = (got == expected) or (str(got).lower() == str(expected).lower())
        results.append((PASS if ok else FAIL, label, f"Expected {expected!r}, got {got!r}"))
    except Exception as e:
        results.append((FAIL, label, f"Error: {e}"))

# ── Lab 1 ──────────────────────────────────────────────────────────────────
print("\n── Lab 1: Safe Input ──")
out = run("lab1_safe_input.py", "42\nhello\n3.14\nabc\n")
check("Valid int accepted",       out, "42")
check("Invalid int caught",       out, "invalid", "whole number")
check("Valid float accepted",     out, "3.14")
check("Invalid float caught",     out, "invalid", "number")
check("safe_divide 10/2 = 5",     out, "5.0")
check("safe_divide by 0 caught",  out, "cannot divide by zero")
check("safe_index valid",         out, "2")
check("safe_index OOB caught",    out, "out of range")

mod = try_import("lab1_safe_input.py")
if mod:
    if hasattr(mod, "safe_divide"):
        func_check("safe_divide(10,2)=5.0", mod.safe_divide, (10, 2), 5.0)
        func_check("safe_divide(10,0)=None",mod.safe_divide, (10, 0), None)
    if hasattr(mod, "safe_index"):
        func_check("safe_index([1,2,3],0)=1", mod.safe_index, ([1,2,3], 0), 1)
        func_check("safe_index([1,2,3],9)=None",mod.safe_index,([1,2,3],9), None)

# ── Lab 2 ──────────────────────────────────────────────────────────────────
print("\n── Lab 2: Match Router ──")
inp = "hello\nupper python\nreverse abcde\nlength testing\nunknown\nquit\n"
out = run("lab2_match_router.py", inp)
check("hello → Hello World",     out, "hello, world!")
check("upper python → PYTHON",   out, "python")
check("reverse abcde → edcba",   out, "edcba")
check("length testing → 7",      out, "7")
check("unknown command msg",      out, "unknown command")
check("quit → Goodbye",          out, "goodbye")

mod2 = try_import("lab2_match_router.py")
if mod2 and hasattr(mod2, "handle_command"):
    func_check("handle_command hello",       mod2.handle_command, ("hello",), "Hello, World!")
    func_check("handle_command quit",        mod2.handle_command, ("quit",),  "Goodbye!")
    func_check("handle_command exit",        mod2.handle_command, ("exit",),  "Goodbye!")
    func_check("handle_command upper hi",    mod2.handle_command, ("upper","hi"), "HI")
    func_check("handle_command unknown",     mod2.handle_command, ("zap",), "Unknown command: 'zap'")

# ── Lab 3 Challenge ────────────────────────────────────────────────────────
print("\n── Lab 3 Challenge: Robust Calculator ──")
inp = "+\n10\n5\n/\n10\n0\n**\n2\n10\nquit\n"
out = run("lab3_challenge_robust_calc.py", inp)
check("add 10+5=15",     out, "15")
check("div by zero err", out, "zero")
check("pow 2**10=1024",  out, "1024")
check("quit exits",      out, "goodbye")

mod3 = try_import("lab3_challenge_robust_calc.py")
if mod3:
    if hasattr(mod3, "calculate"):
        func_check("calculate add",  mod3.calculate, ("add", 3, 4), 7)
        func_check("calculate +",    mod3.calculate, ("+",  3, 4), 7)
        func_check("calculate div",  mod3.calculate, ("div",10, 2), 5.0)
        func_check("calculate /",    mod3.calculate, ("/",  10, 0), None)
        func_check("calculate pow",  mod3.calculate, ("**", 2, 8), 256)

# ── Summary ────────────────────────────────────────────────────────────────
print("\n" + "="*55)
print(f"{'UNIT 8 RESULTS':^55}")
print("="*55)
passed = sum(1 for r in results if r[0] == PASS)
for status, label, detail in results:
    print(f"{status}  {label}")
    if status == FAIL and detail:
        print(f"      {detail}")
print("-"*55)
print(f"  {passed}/{len(results)} checks passed")
print("="*55)
