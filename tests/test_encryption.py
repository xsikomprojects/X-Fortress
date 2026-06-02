# tests/test_encryption.py
"""
X-FORTRESS Encryption Tests
Powered by XsiKOM DIGITAL PROJECTS
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.dna_code_generator import DNACodeGenerator
from core.quantum_encryption import QuantumEncryption


def test_basic_encryption():
    print("\n🧪 Test 1: Basis Verschluesselung...")
    dna = DNACodeGenerator()
    enc = QuantumEncryption(master_seed=dna.get_identity())
    message = "X-FORTRESS by XsiKOM DIGITAL PROJECTS"
    encrypted = enc.encrypt(message)
    decrypted = enc.decrypt(encrypted)
    assert decrypted == message
    print("   ✅ Verschluesselung korrekt")
    print("   Original:  " + message)
    print("   Decrypted: " + str(decrypted))


def test_ciphertext_not_plaintext():
    print("\n🧪 Test 2: Ciphertext nicht lesbar...")
    dna = DNACodeGenerator()
    enc = QuantumEncryption(master_seed=dna.get_identity())
    message = "Geheime Nachricht"
    encrypted = enc.encrypt(message)
    assert encrypted["ciphertext"] != message
    assert message not in encrypted["ciphertext"]
    print("   ✅ Ciphertext ist verschluesselt")


def test_different_results():
    print("\n🧪 Test 3: Gleicher Text verschieden verschluesselt...")
    dna = DNACodeGenerator()
    enc = QuantumEncryption(master_seed=dna.get_identity())
    message = "Gleiche Nachricht"
    e1 = enc.encrypt(message)
    e2 = enc.encrypt(message)
    assert e1["ciphertext"] != e2["ciphertext"]
    print("   ✅ Gleicher Text - verschiedene Ciphertexte")


def test_integrity_check():
    print("\n🧪 Test 4: Integritaetspruefung...")
    dna = DNACodeGenerator()
    enc = QuantumEncryption(master_seed=dna.get_identity())
    encrypted = enc.encrypt("Geheime Nachricht")
    encrypted["ciphertext"] = "manipuliert123456"
    result = enc.decrypt(encrypted)
    assert result is None
    print("   ✅ Manipulation erkannt")


def test_anti_replay():
    print("\n🧪 Test 5: Anti-Replay-Schutz...")
    dna = DNACodeGenerator()
    enc = QuantumEncryption(master_seed=dna.get_identity())
    encrypted = enc.encrypt("Replay Test")
    r1 = enc.decrypt(encrypted)
    r2 = enc.decrypt(encrypted)
    assert r1 is not None
    assert r2 is None
    print("   ✅ Replay-Angriff blockiert")


def test_layer_count():
    print("\n🧪 Test 6: 7 Schichten aktiv...")
    dna = DNACodeGenerator()
    enc = QuantumEncryption(master_seed=dna.get_identity())
    encrypted = enc.encrypt("Layer Test")
    assert encrypted["layers"] == 7
    print("   ✅ Alle 7 Schichten aktiv")


def test_system_name():
    print("\n🧪 Test 7: System Name in Encrypted...")
    dna = DNACodeGenerator()
    enc = QuantumEncryption(master_seed=dna.get_identity())
    encrypted = enc.encrypt("Test")
    assert encrypted["system"] == "X-FORTRESS"
    assert encrypted["powered_by"] == "XsiKOM DIGITAL PROJECTS"
    print("   ✅ System Name korrekt: " + encrypted["system"])
    print("   ✅ Powered by: " + encrypted["powered_by"])


def test_multiple_messages():
    print("\n🧪 Test 8: Mehrere Nachrichten...")
    dna = DNACodeGenerator()
    enc = QuantumEncryption(master_seed=dna.get_identity())

    messages = [
        "Nachricht 1",
        "X-FORTRESS ist sicher!",
        "XsiKOM DIGITAL PROJECTS",
        "12345",
        "!@#$%^&*()",
    ]

    all_ok = True
    for msg in messages:
        encrypted = enc.encrypt(msg)
        decrypted = enc.decrypt(encrypted)
        if decrypted != msg:
            all_ok = False
            print("   FEHLER bei: " + msg)
        else:
            print("   ✅ OK: " + msg)

    assert all_ok
    print("   ✅ Alle Nachrichten korrekt")


def run_all_tests():
    print("=" * 60)
    print("🧪 X-FORTRESS ENCRYPTION TESTS")
    print("   Powered by XsiKOM DIGITAL PROJECTS")
    print("=" * 60)

    tests = [
        test_basic_encryption,
        test_ciphertext_not_plaintext,
        test_different_results,
        test_integrity_check,
        test_anti_replay,
        test_layer_count,
        test_system_name,
        test_multiple_messages,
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
    print("   Ergebnis: " + str(passed) + "/" + str(len(tests)) + " Tests bestanden")

    if failed == 0:
        print("   ✅ ALLE TESTS BESTANDEN!")
    else:
        print("   ❌ " + str(failed) + " Tests fehlgeschlagen!")

    print("=" * 60)
    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)