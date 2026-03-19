"""
autograder12.py  —  Unit 12: Multiprocessing
Run with:  python autograder12.py
"""
import subprocess, sys, os, importlib.util, time

PASS = "✅ PASS"
FAIL = "❌ FAIL"
results = []

def run(script, stdin_text="", timeout=30):
    try:
        r = subprocess.run(
            [sys.executable, script],
            input=stdin_text, capture_output=True, text=True, timeout=timeout,
            cwd=os.path.dirname(os.path.abspath(script))
        )
        return r.stdout.strip(), r.stderr.strip()
    except FileNotFoundError:
        return "__MISSING__", ""
    except subprocess.TimeoutExpired:
        return "__TIMEOUT__", ""

def check(label, got, *fragments):
    if got in ("__MISSING__", "__TIMEOUT__"):
        results.append((FAIL, label, got)); return
    missing = [f for f in fragments if str(f).lower() not in got.lower()]
    if not missing:
        results.append((PASS, label, ""))
    else:
        results.append((FAIL, label, f"Missing: {missing}"))

def ok(label, cond, detail=""):
    results.append((PASS if cond else FAIL, label, str(detail)))

def try_import(path):
    try:
        spec = importlib.util.spec_from_file_location("student", path)
        mod = importlib.util.module_from_spec(spec)
        # Don't exec — just load to check function existence
        return spec, mod
    except Exception:
        return None, None

LAB_DIR = os.path.dirname(os.path.abspath(__file__))

# ── Lab 1 ──────────────────────────────────────────────────────────────────
print("\n── Lab 1: Basic Multiprocessing ──")
out, err = run("lab1_basic_multiprocessing.py", timeout=20)
check("Workers spawn and finish",     out, "worker-1", "worker-2", "worker-3")
check("All workers finished msg",     out, "all workers finished")
check("Sequential time shown",        out, "sequential time")
check("Parallel time shown",          out, "parallel time")
check("Computed squares shown",       out, "computed")
check("Parallel faster (timing mention)", out, "faster")
# Parallel should be notably faster than sequential (5 * 0.1s = 0.5s sequential)
# Just verify both timings are mentioned — actual comparison is hard to assert
ok("No crash/error in lab1",         "__MISSING__" not in out and "__TIMEOUT__" not in out)

# ── Lab 2 ──────────────────────────────────────────────────────────────────
print("\n── Lab 2: Pool & Queue ──")
out, err = run("lab2_pool_queue.py", timeout=20)
check("Factorials shown",            out, "120", "5040", "3628800")
check("Primes 2-29 shown",           out, "2", "3", "5", "7", "11", "13", "17", "19", "23", "29")
check("Producer produced items",     out, "produced")
check("Consumer consumed items",     out, "consumed")
check("Results uppercased",          out, "hello".upper())
check("WORLD in results",            out, "WORLD")
check("PYTHON in results",           out, "PYTHON")
ok("No crash in lab2",               "__MISSING__" not in out and "__TIMEOUT__" not in out)

# Verify is_prime logic by importing safely
try:
    import importlib.util as ilu
    spec = ilu.spec_from_file_location("lab2", "lab2_pool_queue.py")
    if spec:
        mod = ilu.module_from_spec(spec)
        # Manually exec just the module-level functions without __main__ guard
        with open("lab2_pool_queue.py") as f:
            src = f.read()
        # Extract just function defs
        ns = {}
        exec(src.split("if __name__")[0], ns)
        if "is_prime" in ns:
            ok("is_prime(2)=True",    ns["is_prime"](2)  == True)
            ok("is_prime(4)=False",   ns["is_prime"](4)  == False)
            ok("is_prime(17)=True",   ns["is_prime"](17) == True)
            ok("is_prime(1)=False",   ns["is_prime"](1)  == False)
        if "compute_factorial" in ns:
            ok("factorial(5)=120",    ns["compute_factorial"](5)  == 120)
            ok("factorial(0)=1",      ns["compute_factorial"](0)  == 1)
            ok("factorial(7)=5040",   ns["compute_factorial"](7)  == 5040)
except Exception as e:
    results.append((FAIL, "Function unit tests", str(e)))

# ── Lab 3 Challenge ────────────────────────────────────────────────────────
print("\n── Lab 3 Challenge: Pipeline ──")
out, err = run("lab3_challenge_pipeline.py", timeout=30)
check("Generator produced msg",      out, "generator: produced 50")
check("Processor processed msg",     out, "processor: processed 50")
check("Aggregator collected msg",    out, "aggregator: collected 50")
check("Pipeline Report header",      out, "pipeline report")
check("Total numbers = 50",          out, "total numbers", "50")
check("Even numbers shown",          out, "even numbers")
check("Odd numbers shown",           out, "odd numbers")
check("Min/Max shown",               out, "min", "max")
check("Mean shown",                  out, "mean")
check("Top 5 squared shown",         out, "top 5")
check("Prime originals shown",       out, "prime originals")

report_path = os.path.join(LAB_DIR, "pipeline_report.txt")
if os.path.exists(report_path):
    with open(report_path) as f:
        rpt = f.read().lower()
    ok("Report file has 50 numbers",  "50" in rpt)
    ok("Report file has pipeline",    "pipeline" in rpt)
    ok("Report file has mean",        "mean" in rpt)
else:
    results.append((FAIL, "pipeline_report.txt created", "File not found"))

ok("No crash in lab3",               "__MISSING__" not in out and "__TIMEOUT__" not in out,
   f"stderr: {err[:200]}" if err else "")

# ── Summary ────────────────────────────────────────────────────────────────
print("\n" + "="*55)
print(f"{'UNIT 12 RESULTS':^55}")
print("="*55)
passed = sum(1 for r in results if r[0] == PASS)
for status, label, detail in results:
    print(f"{status}  {label}")
    if status == FAIL and detail:
        print(f"      {detail}")
print("-"*55)
print(f"  {passed}/{len(results)} checks passed")
print("="*55)
