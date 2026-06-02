# tests/test_notification.py
# X-FORTRESS Notification Tests
# Powered by XsiKOM DIGITAL PROJECTS

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.notification_system import NotificationSystem, AlertLevel


def make_notifier(enabled=False):
    config = {
        "email_notifications": {
            "enabled":        enabled,
            "smtp_server":    "smtp.gmail.com",
            "smtp_port":      587,
            "sender_email":   "test@test.com",
            "receiver_email": "admin@test.com",
            "password":       "test",
            "notify_on":      ["CRITICAL", "FORTRESS_BREACH"],
        }
    }
    return NotificationSystem(config)


def test_init():
    print("\nTest 1: Initialisierung...")
    n = make_notifier()
    assert n.SYSTEM_NAME == "X-FORTRESS"
    assert n.POWERED_BY  == "XsiKOM DIGITAL PROJECTS"
    assert n.enabled     is False
    print("   OK: Notification System initialisiert")


def test_alert_logged():
    print("\nTest 2: Alert wird geloggt...")
    n = make_notifier()
    n.send_alert("CRITICAL", "1.2.3.4", "sql_injection", "Test")
    assert len(n.all_alerts) == 1
    assert n.all_alerts[0].source_ip == "1.2.3.4"
    print("   OK: Alert geloggt")


def test_alert_queue():
    print("\nTest 3: Alert Queue...")
    n = make_notifier()
    n.send_alert("HIGH",     "1.1.1.1", "xss",           "XSS")
    n.send_alert("CRITICAL", "2.2.2.2", "sql_injection",  "SQL")
    assert len(n.alert_queue) == 2
    print("   OK: " + str(len(n.alert_queue)) + " Alarme in Queue")


def test_recent_alerts():
    print("\nTest 4: Letzte Alarme abrufen...")
    n = make_notifier()
    n.send_alert("CRITICAL", "3.3.3.3", "xss",     "Test 1")
    n.send_alert("HIGH",     "4.4.4.4", "bruteforce","Test 2")
    alerts = n.get_recent_alerts(5)
    assert len(alerts) == 2
    assert "level" in alerts[0]
    assert "ip"    in alerts[0]
    print("   OK: " + str(len(alerts)) + " Alarme abgerufen")


def test_stats():
    print("\nTest 5: Statistiken...")
    n = make_notifier()
    n.send_alert("CRITICAL", "5.5.5.5", "sql_injection", "SQL")
    n.send_alert("HIGH",     "6.6.6.6", "xss",           "XSS")
    stats = n.get_stats()
    assert stats["total"] == 2
    print("   OK: Stats: " + str(stats))


def test_cooldown():
    print("\nTest 6: Cooldown...")
    n = make_notifier()
    r1 = n.send_alert("CRITICAL", "7.7.7.7", "sql", "Test")
    r2 = n.send_alert("CRITICAL", "7.7.7.7", "sql", "Test")
    assert len(n.all_alerts) == 2
    print("   OK: Cooldown funktioniert")


def test_alert_id():
    print("\nTest 7: Alert ID...")
    n = make_notifier()
    n.send_alert("CRITICAL", "8.8.8.8", "xss", "Test")
    assert len(n.all_alerts) > 0
    alert = n.all_alerts[0]
    assert alert.alert_id.startswith("ALERT-")
    print("   OK: Alert ID: " + alert.alert_id)


def test_status():
    print("\nTest 8: Status abrufen...")
    n  = make_notifier()
    st = n.get_status()
    assert "System"     in st
    assert "Powered by" in st
    assert "E-Mail"     in st
    print("   OK: Status hat alle Felder")


def test_alert_levels():
    print("\nTest 9: Alarm-Level...")
    n = make_notifier()
    for level in ["INFO", "WARNING", "HIGH", "CRITICAL"]:
        n.send_alert(level, "9.9.9.9", "test", "Test")
    assert len(n.all_alerts) == 4
    print("   OK: Alle Level funktionieren")


def test_system_name():
    print("\nTest 10: System Name...")
    n = make_notifier()
    assert n.SYSTEM_NAME == "X-FORTRESS"
    assert n.POWERED_BY  == "XsiKOM DIGITAL PROJECTS"
    print("   OK: " + n.SYSTEM_NAME + " | " + n.POWERED_BY)


def run_all_tests():
    print("=" * 60)
    print("X-FORTRESS NOTIFICATION TESTS")
    print("Powered by XsiKOM DIGITAL PROJECTS")
    print("=" * 60)

    tests = [
        test_init,
        test_alert_logged,
        test_alert_queue,
        test_recent_alerts,
        test_stats,
        test_cooldown,
        test_alert_id,
        test_status,
        test_alert_levels,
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