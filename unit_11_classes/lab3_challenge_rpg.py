# Unit 11 - Challenge Lab: RPG Character System
# ================================================
# Build a mini RPG class hierarchy.
# Builds on: exceptions (Unit 8), loops (Unit 5), random (Unit 9),
#             file I/O (Unit 10), lists (Unit 4).
#
# CLASS — Character  (base class)
#   __init__(self, name, hp, attack_power)
#     name: str
#     hp: int          (current hit points)
#     max_hp: int      (set to initial hp)
#     attack_power: int
#     alive: bool      (True if hp > 0)
#
#   take_damage(self, amount)
#     → Reduces hp by amount (minimum 0)
#     → If hp reaches 0: set alive = False, print "<n> has been defeated!"
#     → Otherwise: print "<n> takes <amount> damage. HP: <hp>/<max_hp>"
#
#   heal(self, amount)
#     → Increases hp by amount, capped at max_hp
#     → Print: "<n> heals <amount> HP. HP: <hp>/<max_hp>"
#
#   attack(self, target)
#     → Uses random.randint to roll damage: 1 to self.attack_power
#     → Calls target.take_damage(rolled_damage)
#     → Print: "<self.name> attacks <target.name> for <damage> damage!"
#
#   __str__(self)
#     → "<name> | HP: <hp>/<max_hp> | ATK: <attack_power>"
#
# CLASS — Warrior(Character)
#   __init__(self, name)
#     → Calls super().__init__ with hp=120, attack_power=15
#     → Extra attribute: shield = 20 (flat damage reduction)
#
#   take_damage(self, amount)
#     → Reduces damage by shield before calling super().take_damage()
#     → Effective damage = max(0, amount - self.shield)
#     → Print: "<n> blocks <shield> damage!"  (before calling super)
#
# CLASS — Mage(Character)
#   __init__(self, name)
#     → Calls super().__init__ with hp=70, attack_power=25
#     → Extra attribute: mana = 50
#
#   spell_blast(self, target)
#     → Costs 15 mana. If mana < 15: print "Not enough mana!" and return
#     → Deals attack_power * 2 damage (no random — fixed)
#     → Deducts mana, prints: "<n> casts Spell Blast for <dmg> damage! Mana: <mana>"
#
# BATTLE SIMULATION
#   Write a function: simulate_battle(fighter1, fighter2, log_file="battle_log.txt")
#     - Runs a turn-based battle until one fighter is not alive
#     - Each round: fighter1 attacks fighter2, then (if still alive) fighter2 attacks fighter1
#     - If fighter is a Mage and has mana: use spell_blast instead of attack
#     - Print round number each round: "--- Round <n> ---"
#     - Write ALL printed output to log_file as well (open in "w" mode before loop)
#     - After battle: print and log "<winner> wins after <n> rounds!"
#
# Demonstrate:
#   w = Warrior("Thor")
#   m = Mage("Merlin")
#   simulate_battle(w, m)
#
# Constraints:
#   - Warrior and Mage must call super().__init__()
#   - simulate_battle must write to a file using open()
#   - Use random for Character.attack()
#   - Warrior.take_damage must call super().take_damage()

