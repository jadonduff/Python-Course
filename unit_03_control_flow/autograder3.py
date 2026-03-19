"""
autograder3.py  —  Unit 3: Control Flow
Run with:  python autograder3.py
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
print("\n── Lab 1: Number Classifier ──")
out = run("lab1_number_classifier.py", "12\n")
check("Positive",           out, "positive")
check("Even",               out, "even")
check("Div by 3",           out, "divisible by 3")
check("In range",           out, "in range")

out = run("lab1_number_classifier.py", "-7\n")
check("Negative",           out, "negative")
check("Odd",                out, "odd")
check("Not div by 3",       out, "not divisible by 3")

out = run("lab1_number_classifier.py", "0\n")
check("Zero",               out, "zero")
check("Even (zero)",        out, "even")

out = run("lab1_number_classifier.py", "150\n")
check("Greater than 100",   out, "greater than 100")

out = run("lab1_number_classifier.py", "-200\n")
check("Less than -100",     out, "less than -100")

# ── Lab 2 ──────────────────────────────────────────────────────────────────
print("\n── Lab 2: Login Gate ──")
out = run("lab2_login_gate.py", "admin\npython123\n")
check("Correct login",          out, "access granted")

out = run("lab2_login_gate.py", "admin\nwrongpass\n")
check("Wrong password msg",     out, "wrong password")

out = run("lab2_login_gate.py", "wronguser\npython123\n")
check("User not found msg",     out, "user not found")

out = run("lab2_login_gate.py", "wronguser\nwrongpass\n")
check("Invalid credentials",    out, "invalid credentials")

out = run("lab2_login_gate.py", "admin\nab\n")
check("Account locked (short pass)", out, "locked")

# ── Lab 3 Challenge ────────────────────────────────────────────────────────
print("\n── Lab 3 Challenge: Tax & Tip ──")
# CA + good service: tax=9.5%, tip=18%
# subtotal=100 → tax=9.50, tip=18.00, total=127.50
out = run("lab3_challenge_tax_tip.py", "100\nCA\ngood\n")
check("Subtotal shown",    out, "100")
check("CA tax rate 9.5",   out, "9.5")
check("Tax amount 9.5",    out, "9.5")
check("Tip 18%",           out, "18")
check("Tip amount 18",     out, "18")
check("Total 127.5",       out, "127.5")

# TX + excellent: tax=8.25%, tip=25%
# subtotal=200 → tax=16.50, tip=50.00, total=266.50
out = run("lab3_challenge_tax_tip.py", "200\nTX\nexcellent\n")
check("TX tax 8.25",       out, "8.25")
check("Tip 25%",           out, "25")
check("Total 266.5",       out, "266.5")

# Unknown state + poor: default 6%, 10%
# subtotal=50 → tax=3.00, tip=5.00, total=58.00
out = run("lab3_challenge_tax_tip.py", "50\nZZ\npoor\n")
check("Default tax 6%",    out, "6")
check("Poor tip 10%",      out, "10")
check("Total 58",          out, "58")

# ── Summary ────────────────────────────────────────────────────────────────
print("\n" + "="*55)
print(f"{'UNIT 3 RESULTS':^55}")
print("="*55)
passed = sum(1 for r in results if r[0] == PASS)
for status, label, detail in results:
    print(f"{status}  {label}")
    if status == FAIL and detail:
        print(f"      {detail}")
print("-"*55)
print(f"  {passed}/{len(results)} checks passed")
print("="*55)
