# tests/test_bunker.py
"""
X-FORTRESS Bunker Shield Tests
Powered by XsiKOM DIGITAL PROJECTS
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.bunker_shield import BunkerShield, BunkerStatus


def make_request(ip="192.168.1.1", path="/", payload="", port=80, token=""):
    return {
        "source_ip":  ip,
        "path":       path,
        "payload":    payload,
        "port":       port,
        "auth_token": token,
        "size":       len(payload),
    }


def test_normal_request():
    print("\nTest 1: Normaler Request wird durchgelassen...")
    b = BunkerShield()
    r = b.incoming_request(make_request(path="/public"))
    assert r["allowed"] is True
    assert len(r["layers_passed"]) > 0
    print("   OK: Normaler Request erlaubt")


def test_blocked_by_size():
    print("\nTest 2: Zu grosser Payload wird blockiert...")
    b = BunkerShield()
    r = b.incoming_request(make_request(payload="A" * 11_000_000))
    assert r["allowed"] is False
    print("   OK: Grosser Payload blockiert")


def test_blocked_port():
    print("\nTest 3: Falscher Port wird blockiert...")
    b = BunkerShield()
    r = b.incoming_request(make_request(port=22))
    assert r["allowed"] is False
    print("   OK: Port 22 blockiert")


def test_honeypot_triggered():
    print("\nTest 4: Honeypot wird ausgeloest...")
    b = BunkerShield()
    r = b.incoming_request(make_request(path="/admin/login"))
    assert r["honeypot_triggered"] is True
    assert r["honeypot_data"] is not None
    print("   OK: Honeypot ausgeloest")


def test_env_honeypot():
    print("\nTest 5: .env Honeypot...")
    b = BunkerShield()
    r = b.incoming_request(make_request(path="/.env"))
    assert r["honeypot_triggered"] is True
    print("   OK: .env Honeypot ausgeloest")


def test_session_creation():
    print("\nTest 6: Session erstellen...")
    b     = BunkerShield()
    token = b.create_session("user123")
    assert token is not None
    assert len(token) == 128
    assert token in b.session_tokens
    print("   OK: Session erstellt: " + token[:20] + "...")


def test_self_repair():
    print("\nTest 7: Self-Repair...")
    b = BunkerShield()
    for layer in b.layers.values():
        layer.integrity = 50.0
    b.self_repair()
    for layer in b.layers.values():
        assert layer.integrity > 50.0
    print("   OK: Self-Repair funktioniert")


def test_lockdown():
    print("\nTest 8: Lockdown...")
    b = BunkerShield()
    b._lockdown("Test")
    assert b.lockdown is True
    assert b.status == BunkerStatus.BLACK
    r = b.incoming_request(make_request())
    assert r["allowed"] is False
    print("   OK: Lockdown aktiv")


def test_status():
    print("\nTest 9: Status abrufen...")
    b  = BunkerShield()
    st = b.get_status()
    assert "Status" in st
    assert "Schichten" in st
    assert len(st["Schichten"]) == 7
    print("   OK: Status hat 7 Schichten")


def test_system_name():
    print("\nTest 10: System Name...")
    b = BunkerShield()
    assert b.SYSTEM_NAME == "X-FORTRESS"
    assert b.POWERED_BY  == "XsiKOM DIGITAL PROJECTS"
    print("   OK: " + b.SYSTEM_NAME + " | " + b.POWERED_BY)


def run_all_tests():
    print("=" * 60)
    print("X-FORTRESS BUNKER SHIELD TESTS")
    print("Powered by XsiKOM DIGITAL PROJECTS")
    print("=" * 60)

    tests = [
        test_normal_request,
        test_blocked_by_size,
        test_blocked_port,
        test_honeypot_triggered,
        test_env_honeypot,
        test_session_creation,
        test_self_repair,
        test_lockdown,
        test_status,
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