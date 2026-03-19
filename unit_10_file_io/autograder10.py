"""
autograder10.py  —  Unit 10: File I/O
Run with:  python autograder10.py
"""
import subprocess, sys, os, importlib.util

PASS = "✅ PASS"
FAIL = "❌ FAIL"
results = []

def run(script, stdin_text=""):
    try:
        r = subprocess.run(
            [sys.executable, script],
            input=stdin_text, capture_output=True, text=True, timeout=15,
            cwd=os.path.dirname(os.path.abspath(script))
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

def file_check(label, filepath, *fragments):
    """Check that a file exists and contains fragments."""
    try:
        with open(filepath) as f:
            content = f.read().lower()
        missing = [fr for fr in fragments if str(fr).lower() not in content]
        if not missing:
            results.append((PASS, label, ""))
        else:
            results.append((FAIL, label, f"File missing: {missing}"))
    except FileNotFoundError:
        results.append((FAIL, label, f"File not found: {filepath}"))

def try_import_at(path):
    try:
        spec = importlib.util.spec_from_file_location("student", path)
        mod = importlib.util.module_from_spec(spec)
        old_dir = os.getcwd()
        os.chdir(os.path.dirname(os.path.abspath(path)))
        spec.loader.exec_module(mod)
        os.chdir(old_dir)
        return mod
    except Exception:
        return None

LAB_DIR = os.path.dirname(os.path.abspath(__file__))

# ── Lab 1 ──────────────────────────────────────────────────────────────────
print("\n── Lab 1: Read & Write ──")
out = run("lab1_read_write.py")
check("Roses line present",          out, "roses are red")
check("Violets line present",        out, "violets are blue")
check("Line numbers shown",          out, "1:", "2:")
check("Append lines present",        out, "written in python")
check("Total lines shown",           out, "total lines")
check("Total characters shown",      out, "total characters")
check("Longest line shown",          out, "longest line")

poem_path = os.path.join(LAB_DIR, "poem.txt")
file_check("poem.txt exists with content", poem_path,
           "roses", "violets", "python", "written in python")

# ── Lab 2 ──────────────────────────────────────────────────────────────────
print("\n── Lab 2: CSV Processor ──")
out = run("lab2_csv_processor.py")
check("Alice entry shown",           out, "alice")
check("Bob entry shown",             out, "bob")
check("Total revenue shown",         out, "total revenue")
check("Top seller shown",            out, "top seller")
check("Average price shown",         out, "average price")
# Alice: 10*25=250, Bob: 3*89.99=269.97, Carol: 7*15.5=108.5
# Dave: 12*5=60, Eve: 2*199.99=399.98 → total=1088.45
check("Total 1088.45",               out, "1088.4")
check("Top seller Eve (399.98)",     out, "eve")
check("Avg price ~67.1",             out, "67.")

report_path = os.path.join(LAB_DIR, "report.txt")
file_check("report.txt created",     report_path, "alice", "total revenue", "eve")

# ── Lab 3 Challenge ────────────────────────────────────────────────────────
print("\n── Lab 3 Challenge: Journal ──")
out = run("lab3_challenge_journal.py")
check("Entry added messages",         out, "entry added")
check("Entries displayed numbered",   out, "1:", "2:", "3:", "4:")
check("Timestamps in entries",        out, "2026")   # current year
check("Loops entry shows in search",  out, "loops")
check("Python search finds entries",  out, "found", "matching")
check("Total entries = 4",            out, "4")
check("Journal cleared message",      out, "cleared")

# Import and test functions directly
mod = try_import_at("lab3_challenge_journal.py")
if mod:
    import tempfile, os as _os
    tmp = tempfile.mktemp(suffix=".txt")
    try:
        if hasattr(mod, "add_entry") and hasattr(mod, "read_entries"):
            mod.clear_journal(tmp)
            mod.add_entry("hello world", tmp)
            mod.add_entry("python rocks", tmp)
            entries = mod.read_entries(tmp)
            results.append((PASS if len(entries) == 2 else FAIL,
                            "read_entries returns 2 entries",
                            f"got {len(entries)}"))
            results.append((PASS if any("hello world" in e for e in entries) else FAIL,
                            "entry text preserved", ""))
        if hasattr(mod, "search_entries"):
            matches = mod.search_entries("python", tmp)
            results.append((PASS if len(matches) == 1 else FAIL,
                            "search_entries finds 1 match for 'python'",
                            f"got {len(matches)}"))
        if hasattr(mod, "entry_count"):
            count = mod.entry_count(tmp)
            results.append((PASS if count == 2 else FAIL,
                            "entry_count = 2", f"got {count}"))
    finally:
        if _os.path.exists(tmp):
            _os.remove(tmp)

# ── Summary ────────────────────────────────────────────────────────────────
print("\n" + "="*55)
print(f"{'UNIT 10 RESULTS':^55}")
print("="*55)
passed = sum(1 for r in results if r[0] == PASS)
for status, label, detail in results:
    print(f"{status}  {label}")
    if status == FAIL and detail:
        print(f"      {detail}")
print("-"*55)
print(f"  {passed}/{len(results)} checks passed")
print("="*55)
