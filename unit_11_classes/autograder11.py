"""
autograder11.py  —  Unit 11: Classes
Run with:  python autograder11.py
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

def try_import(path):
    try:
        spec = importlib.util.spec_from_file_location("student", path)
        mod = importlib.util.module_from_spec(spec)
        old = os.getcwd()
        os.chdir(os.path.dirname(os.path.abspath(path)))
        spec.loader.exec_module(mod)
        os.chdir(old)
        return mod
    except Exception as e:
        return None

def ok(label, cond, detail=""):
    results.append((PASS if cond else FAIL, label, detail))

# ── Lab 1 ──────────────────────────────────────────────────────────────────
print("\n── Lab 1: First Classes ──")
out = run("lab1_first_classes.py")
check("Rectangle __str__",       out, "rectangle(width=5, height=3)")
check("Rectangle area=15",       out, "15")
check("Rectangle perimeter=16",  out, "16")
check("is_square False",         out, "false")
check("scale doubles dims",      out, "rectangle(width=10, height=6)")
check("is_square True (4x4)",    out, "true")
check("BankAccount __str__",     out, "bankaccount(owner=alice")
check("Deposited 50",            out, "deposited $50")
check("Withdrew 30",             out, "withdrew $30")
check("Insufficient funds",      out, "insufficient funds")
check("Deposit must be positive",out, "deposit must be positive")

mod = try_import("lab1_first_classes.py")
if mod:
    if hasattr(mod, "Rectangle"):
        r = mod.Rectangle(6, 4)
        ok("Rectangle area 6x4=24",      r.area() == 24)
        ok("Rectangle perimeter 6x4=20", r.perimeter() == 20)
        ok("6x4 not square",             not r.is_square())
        r.scale(2)
        ok("scale(2) width→12",          r.width == 12)
        ok("scale(2) height→8",          r.height == 8)
        r2 = mod.Rectangle(5, 5)
        ok("5x5 is square",              r2.is_square())
    if hasattr(mod, "BankAccount"):
        a = mod.BankAccount("Test", 100.0)
        a.deposit(50)
        ok("balance after deposit=150",  a.balance == 150.0)
        a.withdraw(200)
        ok("balance unchanged after overdraft", a.balance == 150.0)
        a.withdraw(50)
        ok("balance after withdraw=100", a.balance == 100.0)

# ── Lab 2 ──────────────────────────────────────────────────────────────────
print("\n── Lab 2: Classroom ──")
out = run("lab2_classroom.py")
check("Roster printed",          out, "roster")
check("Class average shown",     out, "class average")
check("Top student shown",       out, "top student")
check("Added message",           out, "added")
check("Removed message",         out, "removed")
check("Failing students shown",  out, "failing")
check("Classroom __str__",       out, "classroom(")

mod2 = try_import("lab2_classroom.py")
if mod2 and hasattr(mod2, "Student") and hasattr(mod2, "Classroom"):
    s1 = mod2.Student("TestA", 95)
    s2 = mod2.Student("TestB", 55)
    ok("Student letter A",        s1.letter_grade() == "A")
    ok("Student letter F",        s2.letter_grade() == "F")

    cl = mod2.Classroom("Math")
    cl.add_student(mod2.Student("Ana", 90))
    cl.add_student(mod2.Student("Ben", 70))
    cl.add_student(mod2.Student("Cal", 50))
    ok("class_average = 70",      abs(cl.class_average() - 70.0) < 0.01)
    ok("top_student is Ana",      cl.top_student().name == "Ana")
    ok("failing has Cal",         any(s.name == "Cal" for s in cl.failing_students()))
    ok("failing not Ana",         not any(s.name == "Ana" for s in cl.failing_students()))
    cl.remove_student("Ben")
    ok("student count after remove", len(cl.students) == 2)

# ── Lab 3 Challenge ────────────────────────────────────────────────────────
print("\n── Lab 3 Challenge: RPG ──")
out = run("lab3_challenge_rpg.py")
check("Round 1 shown",           out, "round 1")
check("Warrior attacks",         out, "thor")
check("Mage attacks",            out, "merlin")
check("Spell blast used",        out, "spell blast")
check("Warrior blocks",          out, "blocks")
check("Winner announced",        out, "wins after")
check("Battle log written",      out, "battle_log")

log_path = os.path.join(os.path.dirname(os.path.abspath("lab3_challenge_rpg.py")),
                        "battle_log.txt")
lab_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)))
log_path = os.path.join(lab_dir, "battle_log.txt")
if os.path.exists(log_path):
    with open(log_path) as f:
        log = f.read().lower()
    ok("Log file has round info", "round" in log)
    ok("Log file has winner",     "wins" in log)
else:
    results.append((FAIL, "battle_log.txt created", "File not found"))

mod3 = try_import("lab3_challenge_rpg.py")
if mod3:
    if hasattr(mod3, "Warrior") and hasattr(mod3, "Character"):
        w = mod3.Warrior("TestWarrior")
        ok("Warrior hp=120",         w.hp == 120)
        ok("Warrior shield=20",      w.shield == 20)
        ok("Warrior alive=True",     w.alive)
        w.take_damage(10)   # 10 - 20 shield = 0 effective
        ok("Warrior blocks all of 10dmg", w.hp == 120)
        w.take_damage(30)   # 30-20=10 effective
        ok("Warrior takes 10 of 30dmg",   w.hp == 110)
    if hasattr(mod3, "Mage"):
        m = mod3.Mage("TestMage")
        ok("Mage hp=70",             m.hp == 70)
        ok("Mage mana=50",           m.mana == 50)
        dummy = mod3.Warrior("Dummy")
        m.spell_blast(dummy)
        ok("spell_blast costs 15 mana", m.mana == 35)
        ok("spell_blast deals 50 dmg",  dummy.hp == 120 - max(0, 50 - dummy.shield))

# ── Summary ────────────────────────────────────────────────────────────────
print("\n" + "="*55)
print(f"{'UNIT 11 RESULTS':^55}")
print("="*55)
passed = sum(1 for r in results if r[0] == PASS)
for status, label, detail in results:
    print(f"{status}  {label}")
    if status == FAIL and detail:
        print(f"      {detail}")
print("-"*55)
print(f"  {passed}/{len(results)} checks passed")
print("="*55)
