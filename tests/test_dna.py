# tests/test_dna.py
"""
X-FORTRESS DNA Tests
Powered by XsiKOM DIGITAL PROJECTS
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.dna_code_generator import DNACodeGenerator


def test_dna_generation():
    print("\n🧪 Test 1: DNA Generation...")
    dna = DNACodeGenerator()
    assert dna.dna_sequence is not None
    assert len(dna.get_identity()) == 32
    print("   ✅ DNA erfolgreich generiert")


def test_dna_uniqueness():
    print("\n🧪 Test 2: DNA Einzigartigkeit...")
    dna1 = DNACodeGenerator()
    dna2 = DNACodeGenerator()
    assert dna1.get_identity() != dna2.get_identity()
    print("   ✅ DNAs sind einzigartig")
    print("   DNA1: " + dna1.get_identity())
    print("   DNA2: " + dna2.get_identity())


def test_dna_integrity():
    print("\n🧪 Test 3: DNA Integritaet...")
    dna = DNACodeGenerator()
    result = dna.verify_integrity()
    assert result is True
    print("   ✅ Integritaet verifiziert")


def test_dna_mutation():
    print("\n🧪 Test 4: DNA Mutation...")
    dna = DNACodeGenerator()
    mutation = dna.mutate()
    assert mutation is not None
    assert len(mutation) == 128
    assert dna.mutation_counter == 1
    print("   ✅ Mutation erfolgreich")
    print("   Mutation: " + mutation[:32] + "...")


def test_dna_layers():
    print("\n🧪 Test 5: DNA Schichten...")
    dna = DNACodeGenerator()

    layer_names = [
        "layer_1_base",
        "layer_2_mutation",
        "layer_3_temporal",
        "layer_4_crypto",
        "layer_5_entangled",
        "layer_6_hardware",
        "layer_7_master",
    ]

    for layer_key in layer_names:
        assert layer_key in dna.dna_sequence, "Layer fehlt: " + layer_key
        print("   ✅ " + layer_key + " vorhanden")


def test_dna_export():
    print("\n🧪 Test 6: DNA Export...")
    dna = DNACodeGenerator()
    card = dna.export_dna_card()
    assert card is not None
    assert len(card) > 0
    print("   ✅ DNA-Karte exportiert mit " + str(len(card)) + " Feldern")
    for k, v in card.items():
        print("   " + str(k) + ": " + str(v))


def test_dna_system_name():
    print("\n🧪 Test 7: System Name...")
    dna = DNACodeGenerator()
    assert dna.SYSTEM_NAME == "X-FORTRESS"
    assert dna.POWERED_BY == "XsiKOM DIGITAL PROJECTS"
    print("   ✅ System: " + dna.SYSTEM_NAME)
    print("   ✅ Powered: " + dna.POWERED_BY)


def test_dna_identity_length():
    print("\n🧪 Test 8: DNA Identity Laenge...")
    dna = DNACodeGenerator()
    identity = dna.get_identity()
    assert len(identity) == 32
    assert identity.isalnum()
    print("   ✅ Identity Laenge: " + str(len(identity)))
    print("   ✅ Identity: " + identity)


def run_all_tests():
    print("=" * 60)
    print("🧪 X-FORTRESS DNA TESTS")
    print("   Powered by XsiKOM DIGITAL PROJECTS")
    print("=" * 60)

    tests = [
        test_dna_generation,
        test_dna_uniqueness,
        test_dna_integrity,
        test_dna_mutation,
        test_dna_layers,
        test_dna_export,
        test_dna_system_name,
        test_dna_identity_length,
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