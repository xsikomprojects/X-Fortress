# main.py - X-FORTRESS Phase 3
# Powered by XsiKOM DIGITAL PROJECTS

import json
import sys
import time
from pathlib import Path
from datetime import datetime

from core.dna_code_generator       import DNACodeGenerator
from core.quantum_encryption       import QuantumEncryption
from core.neural_firewall          import NeuralFirewall, NetworkEvent
from core.hacker_tracker           import HackerTracker
from core.bunker_shield            import BunkerShield
from core.stealth_engine           import StealthEngine
from core.advanced_stealth         import AdvancedStealth
from core.intelligent_decoy_engine import IntelligentDecoyEngine

BANNER = """
X-FORTRESS - Phase 3
Bunker Shield + Stealth Engine + Intelligent Decoy
Powered by XsiKOM DIGITAL PROJECTS
"""

MENU = """
  X-FORTRESS PHASE 3 - HAUPTMENUE
  XsiKOM DIGITAL PROJECTS
  --------------------------------
  [1]  DNA-Info
  [2]  Firewall Demo
  [3]  Hacker Tracker Demo
  [4]  Bunker Shield Demo
  [5]  Stealth Engine Demo
  [6]  System Status
  [7]  Alle Tests
  [8]  Beenden
  --------------------------------
  Deine Wahl: """


class XFortressPhase3:

    def __init__(self):
        print(BANNER)
        self.config = self._load_config()

        print("INITIALISIERUNG PHASE 3...")
        print()

        # Phase 1
        self.dna = DNACodeGenerator()
        print()
        self.encryption = QuantumEncryption(
            master_seed=self.dna.get_identity()
        )
        print()

        # Phase 2
        self.firewall = NeuralFirewall()
        print()
        self.tracker  = HackerTracker()
        print()

        # Phase 3
        self.bunker  = BunkerShield()
        print()
        self.stealth = StealthEngine()
        print()
        self.advanced = AdvancedStealth(
            dna_signature=self.dna.get_identity(),
            encryption=self.encryption,
        )
        print()
        self.decoy = IntelligentDecoyEngine()

        print()
        print("=" * 60)
        print("X-FORTRESS PHASE 3 BEREIT!")
        print("DNA:     " + self.dna.get_identity())
        print("Bunker:  7 Schichten aktiv")
        print("Stealth: Maximum")
        print("Decoy:   " + str(len(self.advanced.decoys)) + " Systeme")
        print("Powered: XsiKOM DIGITAL PROJECTS")
        print("=" * 60)
        print()

    def _load_config(self):
        p = Path("fortress_config.json")
        if not p.exists():
            print("FEHLER: fortress_config.json fehlt!")
            sys.exit(1)
        with open(p, encoding="utf-8") as f:
            return json.load(f)

    def run(self):
        while True:
            choice = input(MENU).strip()

            if   choice == "1": self._show_dna()
            elif choice == "2": self._firewall_demo()
            elif choice == "3": self._tracker_demo()
            elif choice == "4": self._bunker_demo()
            elif choice == "5": self._stealth_demo()
            elif choice == "6": self._system_status()
            elif choice == "7": self._run_all_tests()
            elif choice == "8":
                print()
                print("X-FORTRESS beendet.")
                print("Powered by XsiKOM DIGITAL PROJECTS")
                print()
                break
            else:
                print("Ungueltige Eingabe!")

    def _show_dna(self):
        print()
        print("DNA-IDENTITAETSKARTE")
        print("-" * 40)
        for k, v in self.dna.export_dna_card().items():
            print(str(k) + ": " + str(v))
        print()
        input("Enter druecken...")

    def _firewall_demo(self):
        print()
        print("=" * 60)
        print("NEURAL FIREWALL + STEALTH DEMO")
        print("Powered by XsiKOM DIGITAL PROJECTS")
        print("=" * 60)
        print()

        attacks = [
            ("Normaler Traffic",   "192.168.1.100", "/api/data",    "Hello World",               80),
            ("SQL Injection",      "185.143.223.47","/login",       "OR 1=1 DROP TABLE",         80),
            ("XSS Attack",        "91.214.44.120", "/comment",     "<script>cookie</script>",   80),
            ("Command Injection", "203.0.113.55",  "/exec",        "cat /etc/passwd",           443),
            ("Dir Traversal",     "178.62.33.91",  "/../etc/passwd","../../../etc",             80),
        ]

        print("{:<22} {:<17} {:<12} {:<20}".format(
            "Angriff", "IP", "Level", "Sichtbar fuer Hacker"
        ))
        print("-" * 75)

        for name, ip, path, payload, port in attacks:
            event = NetworkEvent(
                source_ip=ip, destination_ip="10.0.0.1",
                port=port, protocol="HTTP",
                payload=payload, path=path,
                size_bytes=len(payload)
            )
            assessment = self.firewall.analyze_event(event)

            if assessment.threat_level.value >= 2:
                dossier = self.tracker.track_attack(
                    ip,
                    assessment.attack_type.value,
                    payload,
                    assessment.confidence,
                    assessment.patterns_matched
                )
                dossier_dict = self.tracker.get_dossier(dossier.hacker_id) or {}
                stealth_resp = self.advanced.ai_deception(dossier_dict, {"path": path})
            else:
                stealth_resp = self.advanced.zero_delay({"path": path}, assessment.threat_level.name)

            self.advanced.log_silent(
                {"threat": assessment.threat_level.name, "path": path},
                "unknown"
            )

            visible = str(stealth_resp.get("status", 200)) + " (" + str(stealth_resp.get("delay_ms", 0)) + "ms)"

            print("{:<22} {:<17} {:<12} {}".format(
                name,
                ip,
                assessment.threat_level.name,
                visible
            ))
            time.sleep(0.1)

        print()
        print("Angreifer sehen nur normale Antworten!")
        print("Alle Aktivitaeten werden No-Trace protokolliert.")
        print()
        input("Enter druecken...")

    def _tracker_demo(self):
        print()
        print("=" * 60)
        print("HACKER TRACKER DEMO")
        print("=" * 60)
        print()

        scenarios = [
            ("185.143.223.47", "sql_injection",    "sqlmap OR 1=1 UNION SELECT NULL"),
            ("185.143.223.47", "data_exfiltration","SELECT FROM users INTO OUTFILE"),
            ("91.214.44.120",  "xss",              "<script>document.cookie</script>"),
            ("203.0.113.55",   "brute_force",      "hydra admin password123"),
        ]

        for ip, atype, payload in scenarios:
            d = self.tracker.track_attack(ip, atype, payload)
            print("{:<18} {:<25} Score: {:.1f}/100".format(
                ip, atype, d.threat_score
            ))

        threats = self.tracker.get_all_threats()
        print()
        print(str(len(threats)) + " Dossiers erstellt:")
        print()
        for t in threats:
            dos = self.tracker.get_dossier(t["id"])
            if dos:
                print("ID:      " + str(dos.get("ID Hacker-ID", t["id"])))
                print("Profil:  " + str(t["profile"]))
                print("Score:   " + str(t["threat_score"]) + "/100")
                print()

        input("Enter druecken...")

    def _bunker_demo(self):
        print()
        print("=" * 60)
        print("BUNKER SHIELD DEMO - 7 Schichten")
        print("Powered by XsiKOM DIGITAL PROJECTS")
        print("=" * 60)
        print()

        tests = [
            ("Normaler Request",  {"source_ip": "192.168.1.1", "path": "/public", "port": 80, "size": 100}),
            ("Falscher Port",     {"source_ip": "1.2.3.4",     "path": "/data",   "port": 22, "size": 100}),
            ("Honeypot .env",     {"source_ip": "5.6.7.8",     "path": "/.env",   "port": 80, "size": 100}),
            ("Admin Honeypot",    {"source_ip": "9.10.11.12",  "path": "/admin/login", "port": 80, "size": 100}),
            ("Zu gross",          {"source_ip": "13.14.15.16", "path": "/upload", "port": 80, "size": 11000000}),
        ]

        for name, req in tests:
            result = self.bunker.incoming_request(req)

            if result["honeypot_triggered"]:
                status = "HONEYPOT (Hacker getaeuscht!)"
            elif result["allowed"]:
                status = "ERLAUBT"
            else:
                status = "BLOCKIERT"

            layers = len(result["layers_passed"])
            print("{:<20} -> {} | {} Schichten".format(name, status, layers))

        print()
        print("Bunker Status:")
        st = self.bunker.get_status()
        print("  Status:   " + st["Status"])
        print("  Lockdown: " + str(st["Lockdown"]))
        print("  Breaches: " + str(st["Breach-Log"]))
        print()
        input("Enter druecken...")

    def _stealth_demo(self):
        print()
        print("=" * 60)
        print("STEALTH ENGINE + DECOY DEMO")
        print("Powered by XsiKOM DIGITAL PROJECTS")
        print("=" * 60)
        print()

        scenarios = [
            ("Normaler User",     "SAFE",     {"path": "/api/data"}),
            ("SQL Hacker",        "CRITICAL", {"path": "/login",    "skill_level": 7.5}),
            ("APT Gruppe",        "CRITICAL", {"path": "/.env",     "skill_level": 9.0}),
            ("Brute Force",       "HIGH",     {"path": "/wp-login", "skill_level": 3.0}),
        ]

        for name, threat, req in scenarios:
            dossier = {"skill_level": req.pop("skill_level", 4.0), "profile": "Unknown"}
            if threat in ("SAFE", "LOW"):
                resp = self.advanced.zero_delay(req, threat)
            else:
                resp = self.advanced.ai_deception(dossier, req)

            self.advanced.log_silent({"scenario": name, "threat": threat}, "demo")

            print("Szenario:   " + name)
            print("Bedrohung:  " + threat)
            print("Hacker sieht:")
            print("  Status:   " + str(resp.get("status", 200)))
            print("  Delay:    " + str(resp.get("delay_ms", 0)) + "ms")
            print("  Deception:" + str(resp.get("deception", resp.get("stealth", "none"))))
            print()

        adv_st = self.advanced.get_status()
        print("Advanced Stealth Status:")
        for k, v in adv_st.items():
            print("  " + str(k) + ": " + str(v))

        print()
        input("Enter druecken...")

    def _system_status(self):
        print()
        print("=" * 60)
        print("X-FORTRESS SYSTEM STATUS - PHASE 3")
        print("Powered by XsiKOM DIGITAL PROJECTS")
        print("=" * 60)
        print()

        sections = [
            ("DNA",            self.dna.export_dna_card()),
            ("Neural Firewall",self.firewall.get_firewall_status()),
            ("Hacker Tracker", self.tracker.get_tracker_status()),
            ("Bunker Shield",  self.bunker.get_status()),
            ("Stealth Engine", self.stealth.get_status()),
            ("Advanced Stealth",self.advanced.get_status()),
            ("Decoy Engine",   self.decoy.get_status()),
        ]

        for section_name, data in sections:
            print("--- " + section_name + " ---")
            if isinstance(data, dict):
                for k, v in list(data.items())[:5]:
                    if not isinstance(v, dict):
                        print("  " + str(k) + ": " + str(v))
            print()

        input("Enter druecken...")

    def _run_all_tests(self):
        print()
        print("Starte alle Tests...")
        print()

        import tests.test_dna                as t1
        import tests.test_encryption         as t2
        import tests.test_firewall           as t3
        import tests.test_tracker            as t4
        import tests.test_bunker             as t5

        results = []
        for name, module in [
            ("DNA",        t1),
            ("Encryption", t2),
            ("Firewall",   t3),
            ("Tracker",    t4),
            ("Bunker",     t5),
        ]:
            try:
                ok = module.run_all_tests()
                results.append((name, ok))
            except Exception as e:
                print("Fehler in " + name + ": " + str(e))
                results.append((name, False))

        print()
        print("=" * 40)
        print("GESAMT-ERGEBNIS:")
        print()
        for name, ok in results:
            sym = "OK" if ok else "FEHLER"
            print("[" + sym + "] " + name)

        all_ok = all(r[1] for r in results)
        print()
        print("ALLE TESTS BESTANDEN!" if all_ok else "FEHLER GEFUNDEN!")
        print()
        input("Enter druecken...")


if __name__ == "__main__":
    try:
        XFortressPhase3().run()
    except KeyboardInterrupt:
        print("\nX-FORTRESS unterbrochen.")
        print("Powered by XsiKOM DIGITAL PROJECTS")
    except Exception as e:
        print("\nFehler: " + str(e))
        import traceback
        traceback.print_exc()
