# tests/test_healing.py
# X-FORTRESS Self-Healing Tests
# Powered by XsiKOM DIGITAL PROJECTS

import sys
import os
import time
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.self_healing import SelfHealingEngine


def test_register():
    print("\nTest 1: Komponente registrieren...")
    h = SelfHealingEngine()
    h.register("test_comp", {"status": "active", "value": 42})
    assert "test_comp" in h.checksums
    assert "test_comp" in h.golden_state
    print("   OK: Komponente registriert")


def test_healthy_check():
    print("\nTest 2: Gesunder Check...")
    h = SelfHealingEngine()
    h.register("comp1", {"status": "active"})
    h.register("comp2", {"value": 100})
    state  = {"comp1": {"status": "active"}, "comp2": {"value": 100}}
    result = h.check(state)
    assert result["healthy"] is True
    assert result["issues_found"] == 0
    assert result["repairs_made"] == 0
    print("   OK: System gesund - keine Repairs noetig")


def test_manipulation_detected():
    print("\nTest 3: Manipulation erkannt...")
    h = SelfHealingEngine()
    h.register("firewall", {"rules": 100, "active": True})
    state  = {"firewall": {"rules": 0, "active": False}}
    result = h.check(state)
    assert result["issues_found"] > 0
    print("   OK: Manipulation erkannt!")


def test_auto_repair():
    print("\nTest 4: Auto-Repair...")
    h = SelfHealingEngine()
    h.register("bunker", {"integrity": 100.0, "layers": 7})
    state  = {"bunker": {"integrity": 0.0, "layers": 0}}
    result = h.check(state)
    assert result["repairs_made"] > 0
    assert h.heal_count > 0
    print("   OK: Auto-Repair ausgefuehrt: " + str(result["repairs_made"]) + " Reparatur(en)")


def test_integrity_score_perfect():
    print("\nTest 5: Integritaets-Score 100%...")
    h = SelfHealingEngine()
    h.register("dna",  {"id": "abc123"})
    h.register("enc",  {"layers": 7})
    state = {"dna": {"id": "abc123"}, "enc": {"layers": 7}}
    score = h.integrity_score(state)
    assert score == 100.0
    print("   OK: Score: " + str(score) + "%")


def test_integrity_score_damaged():
    print("\nTest 6: Integritaets-Score beschaedigt...")
    h = SelfHealingEngine()
    h.register("dna", {"id": "abc123"})
    h.register("enc", {"layers": 7})
    state = {"dna": {"id": "MANIPULIERT"}, "enc": {"layers": 7}}
    score = h.integrity_score(state)
    assert score < 100.0
    print("   OK: Score: " + str(score) + "% (Schaden erkannt)")


def test_repair_log():
    print("\nTest 7: Repair-Log...")
    h = SelfHealingEngine()
    h.register("stealth", {"mode": "maximum"})
    state = {"stealth": {"mode": "disabled"}}
    h.check(state)
    log = h.get_repair_history(5)
    assert len(log) > 0
    assert "component" in log[0]
    print("   OK: " + str(len(log)) + " Eintraege im Repair-Log")


def test_snapshot():
    print("\nTest 8: Snapshot erstellen...")
    h  = SelfHealingEngine()
    h.register("comp", {"val": 1})
    sn = h.take_snapshot()
    assert sn is not None
    assert "timestamp" in sn
    assert len(h.snapshots) > 0
    print("   OK: Snapshot erstellt")


def test_register_all():
    print("\nTest 9: Alle Komponenten registrieren...")
    h = SelfHealingEngine()
    components = {
        "dna":      {"id": "abc"},
        "firewall": {"active": True},
        "bunker":   {"layers": 7},
        "stealth":  {"mode": "max"},
    }
    h.register_all(components)
    assert len(h.checksums) == 4
    print("   OK: " + str(len(h.checksums)) + " Komponenten registriert")


def test_system_name():
    print("\nTest 10: System Name...")
    h = SelfHealingEngine()
    assert h.SYSTEM_NAME == "X-FORTRESS"
    assert h.POWERED_BY  == "XsiKOM DIGITAL PROJECTS"
    print("   OK: " + h.SYSTEM_NAME + " | " + h.POWERED_BY)


def run_all_tests():
    print("=" * 60)
    print("X-FORTRESS SELF-HEALING TESTS")
    print("Powered by XsiKOM DIGITAL PROJECTS")
    print("=" * 60)

    tests = [
        test_register,
        test_healthy_check,
        test_manipulation_detected,
        test_auto_repair,
        test_integrity_score_perfect,
        test_integrity_score_damaged,
        test_repair_log,
        test_snapshot,
        test_register_all,
        test_system_name,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print("   FEHLGESCHLAGEN: " + str(e))
            failed += 1
        except Exception as e:
            print("   FEHLER: " + str(e))
            import traceback
            traceback.print_exc()
            failed += 1

    print()
    print("=" * 60)
    print("Ergebnis: " + str(passed) + "/" + str(len(tests)))
    if failed == 0:
        print("ALLE TESTS BESTANDEN!")
    else:
        print(str(failed) + " Tests fehlgeschlagen!")
    print("=" * 60)
    return failed == 0


if __name__ == "__main__":
    sys.exit(0 if run_all_tests() else 1)