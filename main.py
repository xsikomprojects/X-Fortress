# main.py
"""
X-FORTRESS - The Ultimate Cybersecurity System
Powered by XsiKOM DIGITAL PROJECTS
PHASE 1 - DNA + QUANTUM ENCRYPTION
"""

import json
import sys
from pathlib import Path
from datetime import datetime

from core.dna_code_generator import DNACodeGenerator
from core.quantum_encryption import QuantumEncryption

BANNER = """
╔══════════════════════════════════════════════════════════════════╗
║  ██╗  ██╗      ███████╗ ██████╗ ██████╗ ████████╗██████╗███████╗║
║  ╚██╗██╔╝      ██╔════╝██╔═══██╗██╔══██╗╚══██╔══╝██╔══█████╔══╝║
║   ╚███╔╝  ████╗█████╗  ██║   ██║██████╔╝   ██║   ██████╔╝███╗  ║
║   ██╔██╗  ╚═══╝██╔══╝  ██║   ██║██╔══██╗   ██║   ██╔══██╗╚══██╗║
║  ██╔╝ ██╗      ██║     ╚██████╔╝██║  ██║   ██║   ██║  ████████║║
║  ╚═╝  ╚═╝      ╚═╝      ╚═════╝ ╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╚═════╝║
║                                                                  ║
║         The Ultimate Cybersecurity System                        ║
║         Powered by XsiKOM DIGITAL PROJECTS                       ║
║         Phase 1 - DNA + Quantum Encryption                       ║
╚══════════════════════════════════════════════════════════════════╝
"""

MENU = """
  ┌─────────────────────────────────────────────┐
  │      X-FORTRESS PHASE 1 - HAUPTMENÜ         │
  │      XsiKOM DIGITAL PROJECTS                │
  ├─────────────────────────────────────────────┤
  │  [1]  🧬  DNA-Karte anzeigen                │
  │  [2]  🔬  DNA-Schichten anzeigen            │
  │  [3]  🔐  Verschlüsselungstest              │
  │  [4]  🔄  DNA mutieren                      │
  │  [5]  📊  Encryption Status                 │
  │  [6]  🧪  Alle Tests ausführen              │
  │  [7]  ❌  Beenden                           │
  └─────────────────────────────────────────────┘
  Deine Wahl: """


class XFortressPhase1:
    """X-FORTRESS Phase 1 | XsiKOM DIGITAL PROJECTS"""

    def __init__(self):
        print(BANNER)
        self.config = self._load_config()

        print("  ══════════════════════════════════════════════")
        print("   INITIALISIERUNG - PHASE 1")
        print("  ══════════════════════════════════════════════\n")

        # DNA Generator starten
        self.dna = DNACodeGenerator()
        print()

        # Quantum Encryption mit DNA verbinden
        self.encryption = QuantumEncryption(
            master_seed=self.dna.get_identity()
        )

        # Erfolgs-Banner
        print(f"""
  ╔══════════════════════════════════════════════════════════════╗
  ║  ✅  X-FORTRESS PHASE 1 ERFOLGREICH GESTARTET!              ║
  ║                                                              ║
  ║  🧬  DNA-ID:     {self.dna.get_identity():<42} ║
  ║  🔐  Encryption: 7 Schichten aktiv{' ':<27} ║
  ║  🕐  Zeit:       {datetime.now().strftime('%Y-%m-%d %H:%M:%S'):<42} ║
  ║  ⚡  Powered by: XsiKOM DIGITAL PROJECTS{' ':<21} ║
  ╚══════════════════════════════════════════════════════════════╝
        """)

    def _load_config(self) -> dict:
        p = Path("fortress_config.json")
        if not p.exists():
            print("  ❌ fortress_config.json fehlt!")
            sys.exit(1)
        with open(p, encoding="utf-8") as f:
            return json.load(f)

    def run(self):
        """Hauptmenü"""
        while True:
            choice = input(MENU).strip()

            if choice == "1":
                self._show_dna_card()
            elif choice == "2":
                self._show_dna_layers()
            elif choice == "3":
                self._encryption_demo()
            elif choice == "4":
                self._mutate_dna()
            elif choice == "5":
                self._show_enc_status()
            elif choice == "6":
                self._run_tests()
            elif choice == "7":
                print("\n  🏰 X-FORTRESS wird beendet...")
                print("  ⚡ Powered by XsiKOM DIGITAL PROJECTS\n")
                break
            else:
                print("  ❌ Ungültige Eingabe! Bitte 1-7 wählen.\n")

    def _show_dna_card(self):
        print("\n  🧬 X-FORTRESS DNA-Identitätskarte\n")
        for k, v in self.dna.export_dna_card().items():
            print(f"  {k:<25}: {v}")
        input("\n  [Enter] um fortzufahren...")

    def _show_dna_layers(self):
        print("\n  🔬 DNA-Schichten Übersicht\n")
        for key, info in self.dna.get_layer_info().items():
            print(f"  📐 {key}")
            print(f"     Algorithmus : {info['description']}")
            print(f"     Hash-Preview: {info['hash_preview']}")
            print(f"     Länge       : {info['length']} Zeichen\n")
        input("  [Enter] um fortzufahren...")

    def _encryption_demo(self):
        print("\n  🔐 X-FORTRESS Quantum Verschlüsselungstest\n")
        messages = [
            "X-FORTRESS by XsiKOM DIGITAL PROJECTS",
            "Streng geheimes Dokument 🔐",
            "API-Key: xsk-2025-ultra-secure-fortress",
            "The Ultimate Cybersecurity System!",
        ]
        all_ok = True
        for msg in messages:
            enc = self.encryption.encrypt(msg)
            dec = self.encryption.decrypt(enc)
            ok  = dec == msg
            if not ok:
                all_ok = False
            sym = "✅" if ok else "❌"
            print(f"  {sym} Original    : {msg}")
            print(f"     Ciphertext  : {enc['ciphertext'][:45]}...")
            print(f"     Decrypted   : {dec}")
            print(f"     Schichten   : {enc['layers']}")
            print()

        result = "✅ ALLE TESTS BESTANDEN!" if all_ok else "❌ FEHLER AUFGETRETEN!"
        print(f"  {result}")
        input("\n  [Enter] um fortzufahren...")

    def _mutate_dna(self):
        print("\n  🔄 DNA-Mutation wird ausgeführt...\n")
        before   = self.dna.get_identity()
        mutation = self.dna.mutate()
        print(f"  Vorher    : {before}")
        print(f"  Mutation  : {mutation[:32]}...")
        print(f"  Zähler    : {self.dna.mutation_counter}")
        print(f"  Integrität: {self.dna.verify_integrity()}")
        print(f"  ✅ DNA erfolgreich mutiert!")
        input("\n  [Enter] um fortzufahren...")

    def _show_enc_status(self):
        print("\n  📊 Quantum Encryption Status\n")
        for k, v in self.encryption.get_status().items():
            print(f"  {k:<25}: {v}")
        input("\n  [Enter] um fortzufahren...")

    def _run_tests(self):
        print("\n  🧪 Starte alle Tests...\n")
        import tests.test_dna        as dna_t
        import tests.test_encryption as enc_t
        dna_ok = dna_t.run_all_tests()
        print()
        enc_ok = enc_t.run_all_tests()
        overall = (
            "✅ ALLE TESTS BESTANDEN!"
            if dna_ok and enc_ok
            else "❌ EINIGE TESTS FEHLGESCHLAGEN!"
        )
        print(f"\n  {overall}")
        input("\n  [Enter] um fortzufahren...")


if __name__ == "__main__":
    try:
        xf = XFortressPhase1()
        xf.run()
    except KeyboardInterrupt:
        print("\n\n  ⚠️  X-FORTRESS unterbrochen.")
        print("  ⚡ Powered by XsiKOM DIGITAL PROJECTS\n")
    except FileNotFoundError as e:
        print(f"\n  ❌ Fehler: {e}")
    except Exception as e:
        print(f"\n  ❌ Kritischer Fehler: {e}")
        import traceback
        traceback.print_exc()