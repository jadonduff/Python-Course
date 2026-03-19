"""
autograder1.py  —  Unit 1: Inputs and Outputs
Run with:  python autograder1.py
"""
import subprocess, sys, textwrap

PASS = "✅ PASS"
FAIL = "❌ FAIL"
results = []

def run(script, stdin_text):
    """Run a student script with given stdin, return stdout."""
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

def check(label, got, expected_fragments, forbidden=None):
    """Pass if every fragment appears in output (case-insensitive)."""
    if got == "__MISSING__":
        results.append((FAIL, label, "File not found"))
        return
    if got == "__TIMEOUT__":
        results.append((FAIL, label, "Timed out"))
        return
    got_l = got.lower()
    missing = [f for f in expected_fragments if f.lower() not in got_l]
    bad = [f for f in (forbidden or []) if f.lower() in got_l]
    if not missing and not bad:
        results.append((PASS, label, f"Got: {got!r}"))
    else:
        detail = ""
        if missing:
            detail += f"Missing: {missing}  "
        if bad:
            detail += f"Should not contain: {bad}"
        results.append((FAIL, label, f"Output: {got!r}  |  {detail}"))

# ── Lab 1 ──────────────────────────────────────────────────────────────────
print("\n── Lab 1: Hello, User! ──")
out = run("lab1_hello_user.py", "John\nDoe\n")
check("Greeting with full name",        out, ["john doe"])
check("Character count = 7",            out, ["7"])
check("Uses 'characters' in output",    out, ["character"])

out2 = run("lab1_hello_user.py", "Alice\nWonderland\n")
check("Character count for Alice+Wonderland = 14", out2, ["14"])

# ── Lab 2 ──────────────────────────────────────────────────────────────────
print("\n── Lab 2: Sentence Splitter ──")
out = run("lab2_sentence_splitter.py", "the quick brown fox\n")
check("Word count = 4",       out, ["4"])
check("First word = 'the'",   out, ["the"])
check("Last word = 'fox'",    out, ["fox"])
check("Reversed sentence",    out, ["fox brown quick the"])

out2 = run("lab2_sentence_splitter.py", "hello world\n")
check("Word count = 2 (hello world)", out2, ["2"])
check("Reversed: world hello",        out2, ["world hello"])

# ── Lab 3 Challenge ────────────────────────────────────────────────────────
print("\n── Lab 3 Challenge: Mad Libs ──")
inp = "Alice\nchickens\ndanced\nenormous\nParis\n42\n"
out = run("lab3_challenge_madlibs.py", inp)
check("Name appears",          out, ["alice"])
check("Plural noun appears",   out, ["chickens"])
check("Verb appears",          out, ["danced"])
check("Adjective appears",     out, ["enormous"])
check("Place appears",         out, ["paris"])
check("Number appears",        out, ["42"])
check("Adjective used twice",  out, ["enormous", "enormous"])
check("Place used twice",      out, ["paris", "paris"])
check("Two lines of output",   out.split("\n"), )  # at least 2 lines
two_lines = len([l for l in out.split("\n") if l.strip()]) >= 2
results.append((PASS if two_lines else FAIL, "Two output lines", out))

# ── Summary ────────────────────────────────────────────────────────────────
print("\n" + "="*55)
print(f"{'UNIT 1 RESULTS':^55}")
print("="*55)
passed = sum(1 for r in results if r[0] == PASS)
for status, label, detail in results:
    print(f"{status}  {label}")
    if status == FAIL:
        print(f"      {detail}")
print("-"*55)
print(f"  {passed}/{len(results)} checks passed")
print("="*55)
