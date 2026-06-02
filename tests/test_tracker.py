# tests/test_tracker.py
"""
X-FORTRESS Hacker Tracker Tests
Powered by XsiKOM DIGITAL PROJECTS
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.hacker_tracker import HackerTracker, HackerProfile, TrackingStatus


def test_track_attack():
    print("\n🧪 Test 1: Angriff verfolgen")
    t = HackerTracker()
    d = t.track_attack("1.2.3.4", "sql_injection", "' OR 1=1--")
    assert d is not None
    assert d.hacker_id.startswith("XHACK-")
    assert "1.2.3.4" in d.known_ips
    print(f"   ✅ Hacker ID: {d.hacker_id}")


def test_same_ip_same_hacker():
    print("\n🧪 Test 2: Gleiche IP = gleicher Hacker")
    t  = HackerTracker()
    d1 = t.track_attack("5.5.5.5", "xss", "<script>")
    d2 = t.track_attack("5.5.5.5", "sql_injection", "' OR 1=1")
    assert d1.hacker_id == d2.hacker_id
    assert d2.total_attempts == 2
    print(f"   ✅ Hacker ID konsistent: {d1.hacker_id}")


def test_skill_increases():
    print("\n🧪 Test 3: Skill-Level steigt mit Angriffen")
    t  = HackerTracker()
    d1 = t.track_attack("6.6.6.6", "sql_injection", "' OR 1=1")
    s1 = d1.skill_level
    for i in range(20):
        t.track_attack("6.6.6.6", "command_injection", f"; cat /etc/passwd {i}")
    d2 = t.dossiers[d1.hacker_id]
    assert d2.skill_level >= s1
    print(f"   ✅ Skill: {s1} → {d2.skill_level}")


def test_tool_detection():
    print("\n🧪 Test 4: Tool-Erkennung")
    t = HackerTracker()
    d = t.track_attack(
        "7.7.7.7", "sql_injection",
        "sqlmap detected AND 1=1 UNION ALL SELECT NULL"
    )
    assert "sqlmap" in d.tools_used
    print(f"   ✅ Tools erkannt: {d.tools_used}")


def test_threat_score():
    print("\n🧪 Test 5: Threat-Score Berechnung")
    t = HackerTracker()
    d = t.track_attack("8.8.8.8", "sql_injection", "' OR 1=1")
    assert 0 <= d.threat_score <= 100
    print(f"   ✅ Threat-Score: {d.threat_score}/100")


def test_profile_assignment():
    print("\n🧪 Test 6: Profil-Zuweisung")
    t = HackerTracker()
    d = t.track_attack("9.9.9.9", "sql_injection", "test")
    assert d.profile_type in HackerProfile
    print(f"   ✅ Profil: {d.profile_type.value}")


def test_get_dossier():
    print("\n🧪 Test 7: Dossier Export")
    t   = HackerTracker()
    d   = t.track_attack("10.0.0.1", "xss", "<script>alert(1)</script>")
    dos = t.get_dossier(d.hacker_id)
    assert dos is not None
    assert "🆔 Hacker-ID" in dos
    assert "🎯 Threat-Score" in dos
    print(f"   ✅ Dossier exportiert: {len(dos)} Felder")


def test_get_all_threats():
    print("\n🧪 Test 8: Alle Bedrohungen abrufen")
    t = HackerTracker()
    t.track_attack("11.0.0.1", "sql_injection", "' OR 1=1")
    t.track_attack("11.0.0.2", "xss", "<script>")
    all_t = t.get_all_threats()
    assert len(all_t) == 2
    assert all_t[0]["threat_score"] >= all_t[1]["threat_score"]
    print(f"   ✅ {len(all_t)} Bedrohungen, sortiert nach Score")


def run_all_tests():
    print("=" * 60)
    print("🧪 X-FORTRESS HACKER TRACKER TESTS")
    print("   Powered by XsiKOM DIGITAL PROJECTS")
    print("=" * 60)

    tests = [
        test_track_attack,
        test_same_ip_same_hacker,
        test_skill_increases,
        test_tool_detection,
        test_threat_score,
        test_profile_assignment,
        test_get_dossier,
        test_get_all_threats,
    ]

    passed = failed = 0
    for t in tests:
        try:
            t()
            passed += 1
        except AssertionError as e:
            print(f"   ❌ FEHLGESCHLAGEN: {e}")
            failed += 1
        except Exception as e:
            print(f"   ❌ FEHLER: {e}")
            failed += 1

    print("\n" + "=" * 60)
    print(f"   Ergebnis: {passed}/{len(tests)} Tests bestanden")
    print("   ✅ ALLE TESTS BESTANDEN!" if not failed else f"   ❌ {failed} Tests fehlgeschlagen!")
    print("=" * 60)
    return failed == 0


if __name__ == "__main__":
    sys.exit(0 if run_all_tests() else 1)