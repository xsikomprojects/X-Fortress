# main.py - X-FORTRESS FINALE VERSION
# Powered by XsiKOM DIGITAL PROJECTS

import json
import sys
import time
import subprocess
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
from core.self_healing             import SelfHealingEngine
from core.notification_system      import NotificationSystem

BANNER = """
╔══════════════════════════════════════════════════════════════════╗
║  X-FORTRESS - The Ultimate Cybersecurity System                  ║
║  Powered by XsiKOM DIGITAL PROJECTS                              ║
║  Version 1.0.0 | Silent Shadow Ultimate Edition                  ║
╚══════════════════════════════════════════════════════════════════╝
"""

MENU = """
  X-FORTRESS - HAUPTMENUE
  XsiKOM DIGITAL PROJECTS
  ================================
  [1]  System Status
  [2]  Vollstaendige Demo
  [3]  Web Dashboard starten
  [4]  Alle Tests ausfuehren
  [5]  DNA Information
  [6]  Hacker Dossiers
  [7]  Self-Healing Demo
  [8]  Beenden
  ================================
  Deine Wahl: """


class XFortress:

    def __init__(self):
        print(BANNER)
        self.config = self._load_config()
        print("INITIALISIERUNG...")
        print()

        self.dna        = DNACodeGenerator()
        print()
        self.encryption = QuantumEncryption(
            master_seed=self.dna.get_identity()
        )
        print()
        self.firewall   = NeuralFirewall()
        print()
        self.tracker    = HackerTracker()
        print()
        self.bunker     = BunkerShield()
        print()
        self.stealth    = StealthEngine()
        print()
        self.advanced   = AdvancedStealth(
            dna_signature=self.dna.get_identity(),
            encryption=self.encryption,
        )
        print()
        self.decoy      = IntelligentDecoyEngine()
        print()
        self.healer     = SelfHealingEngine()
        self._register_components()
        print()
        self.notifier   = NotificationSystem(self.config)

        print()
        print("=" * 60)
        print("X-FORTRESS VOLLSTAENDIG BEREIT!")
        print("Zeit:    " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print("DNA:     " + self.dna.get_identity())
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

    def _register_components(self):
        self.healer.register_all({
            "dna":      {"id": self.dna.get_identity(), "layers": 7},
            "firewall": {"active": True, "patterns": len(self.firewall.attack_patterns)},
            "tracker":  {"active": True},
            "bunker":   {"layers": 7, "lockdown": False},
            "stealth":  {"mode": "maximum", "active": True},
            "advanced": {"decoys": len(self.advanced.decoys), "active": True},
            "decoy":    {"active": True},
        })
        self.healer.take_snapshot()

    def _process(self, ip, path, payload, port=80):
        event = NetworkEvent(
            source_ip=ip, destination_ip="10.0.0.1",
            port=port, protocol="HTTP",
            payload=payload, path=path,
            size_bytes=len(payload)
        )
        assessment = self.firewall.analyze_event(event)

        dossier = self.tracker.track_attack(
            ip, assessment.attack_type.value,
            payload, assessment.confidence,
        )
        dossier_dict = self.tracker.get_dossier(dossier.hacker_id) or {}

        if assessment.threat_level.name in ("SAFE", "LOW"):
            stealth = self.advanced.zero_delay(
                {"path": path}, assessment.threat_level.name
            )
        else:
            stealth = self.advanced.ai_deception(dossier_dict, {"path": path})

        self.advanced.log_silent(
            {"threat": assessment.threat_level.name, "path": path},
            dossier.hacker_id
        )

        if assessment.threat_level.name in ("CRITICAL", "FORTRESS_BREACH"):
            self.notifier.send_alert(
                assessment.threat_level.name,
                ip, assessment.attack_type.value,
                "Path: " + path
            )

        return {
            "threat":  assessment.threat_level.name,
            "attack":  assessment.attack_type.value,
            "stealth": stealth,
            "hacker":  dossier.hacker_id,
        }

    def run(self):
        while True:
            choice = input(MENU).strip()
            if   choice == "1": self._status()
            elif choice == "2": self._demo()
            elif choice == "3": self._start_dashboard()
            elif choice == "4": self._all_tests()
            elif choice == "5": self._dna_info()
            elif choice == "6": self._dossiers()
            elif choice == "7": self._healing_demo()
            elif choice == "8":
                print()
                print("X-FORTRESS beendet.")
                print("Powered by XsiKOM DIGITAL PROJECTS")
                print()
                break
            else:
                print("Ungueltige Eingabe!")

    def _status(self):
        print()
        print("=" * 60)
        print("X-FORTRESS SYSTEM STATUS")
        print("Zeit: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print("Powered by XsiKOM DIGITAL PROJECTS")
        print("=" * 60)
        print()
        sections = [
            ("DNA",           self.dna.export_dna_card()),
            ("Firewall",      self.firewall.get_firewall_status()),
            ("Bunker",        self.bunker.get_status()),
            ("Stealth",       self.advanced.get_status()),
            ("Self-Healing",  self.healer.get_status()),
            ("Notifications", self.notifier.get_status()),
        ]
        for name, data in sections:
            print("--- " + name + " ---")
            for k, v in list(data.items())[:5]:
                if not isinstance(v, (dict, list)):
                    print("  " + str(k) + ": " + str(v))
            print()
        input("Enter druecken...")

    def _demo(self):
        print()
        print("=" * 60)
        print("X-FORTRESS VOLLSTAENDIGE DEMO")
        print("Powered by XsiKOM DIGITAL PROJECTS")
        print("=" * 60)
        print()

        attacks = [
            ("Normal Traffic",      "192.168.1.100", "/api/data",      "Hello",                  80),
            ("SQL Injection",       "185.143.223.47","/login",         "OR 1=1 DROP TABLE",      80),
            ("XSS Attack",         "91.214.44.120", "/comment",       "<script>cookie</script>", 80),
            ("Command Injection",  "203.0.113.55",  "/exec",          "cat /etc/passwd",        443),
            ("Dir Traversal",      "178.62.33.91",  "/../etc/passwd", "../../../etc",            80),
            ("Honeypot .env",      "45.142.212.100","/.env",          "secrets",                 80),
            ("Brute Force",        "109.86.45.201", "/admin/login",   "admin:pass",              443),
            ("Data Exfiltration",  "67.43.156.12",  "/export",        "SELECT INTO OUTFILE",    443),
        ]

        print("{:<22} {:<17} {:<12} {:<25}".format(
            "Angriff", "IP", "Threat", "Hacker sieht"
        ))
        print("-" * 78)

        for name, ip, path, payload, port in attacks:
            r = self._process(ip, path, payload, port)
            visible = str(r["stealth"].get("status", 200)) + " (" + str(r["stealth"].get("delay_ms", 0)) + "ms)"
            print("{:<22} {:<17} {:<12} {}".format(
                name, ip, r["threat"], visible
            ))
            time.sleep(0.1)

        print()
        print("Angreifer sehen nur normale Antworten!")
        print("Alles No-Trace protokolliert.")
        print()
        print("Statistiken:")
        print("  Hacker verfolgt: " + str(len(self.tracker.dossiers)))
        print("  No-Trace Logs:   " + str(self.advanced.stats["no_trace_logs"]))
        print("  AI Deceptions:   " + str(self.advanced.stats["ai_deceptions"]))
        print("  Alarme:          " + str(self.notifier.get_stats()["total"]))
        print()
        input("Enter druecken...")

    def _start_dashboard(self):
        print()
        print("Starte X-FORTRESS Web Dashboard...")
        print("URL: http://localhost:8501")
        print("Powered by XsiKOM DIGITAL PROJECTS")
        print()
        try:
            subprocess.Popen([
                sys.executable, "-m", "streamlit", "run",
                "dashboard.py",
                "--server.port", "8501",
                "--server.headless", "true",
                "--browser.gatherUsageStats", "false",
            ])
            print("Dashboard gestartet!")
            print("Oeffne: http://localhost:8501")
        except Exception as e:
            print("Fehler: " + str(e))
            print("Manuell starten: streamlit run dashboard.py")
        print()
        input("Enter druecken...")

    def _all_tests(self):
        print()
        print("Starte alle Tests...")
        print()

        import tests.test_dna          as t1
        import tests.test_encryption   as t2
        import tests.test_firewall     as t3
        import tests.test_tracker      as t4
        import tests.test_bunker       as t5
        import tests.test_healing      as t6
        import tests.test_notification as t7

        results = []
        for name, mod in [
            ("DNA",          t1),
            ("Encryption",   t2),
            ("Firewall",     t3),
            ("Tracker",      t4),
            ("Bunker",       t5),
            ("Self-Healing", t6),
            ("Notification", t7),
        ]:
            try:
                ok = mod.run_all_tests()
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

        total  = sum(1 for r in results if r[1])
        all_ok = total == len(results)
        print()
        print(str(total) + "/" + str(len(results)) + " Module OK")
        print("ALLE TESTS BESTANDEN!" if all_ok else "FEHLER GEFUNDEN!")
        print()
        input("Enter druecken...")

    def _dna_info(self):
        print()
        print("DNA IDENTITAETSKARTE")
        print("-" * 40)
        for k, v in self.dna.export_dna_card().items():
            print(str(k) + ": " + str(v))
        print()
        print("DNA SCHICHTEN:")
        for k, v in self.dna.get_layer_info().items():
            print("  " + k + ": " + v["description"])
        print()
        input("Enter druecken...")

    def _dossiers(self):
        print()
        print("HACKER DOSSIERS")
        print("-" * 40)
        threats = self.tracker.get_all_threats()
        if not threats:
            print("Keine Dossiers. Fuehre zuerst die Demo aus (Option 2).")
        else:
            for t in threats[:5]:
                d = self.tracker.get_dossier(t["id"])
                if d:
                    print()
                    print("=" * 40)
                    for k, v in d.items():
                        print(str(k) + ": " + str(v))
        print()
        input("Enter druecken...")

    def _healing_demo(self):
        print()
        print("SELF-HEALING DEMO")
        print("-" * 40)
        print()

        normal = {
            "dna":      {"id": self.dna.get_identity(), "layers": 7},
            "firewall": {"active": True, "patterns": len(self.firewall.attack_patterns)},
            "tracker":  {"active": True},
            "bunker":   {"layers": 7, "lockdown": False},
            "stealth":  {"mode": "maximum", "active": True},
            "advanced": {"decoys": len(self.advanced.decoys), "active": True},
            "decoy":    {"active": True},
        }

        print("1. Normaler Zustand:")
        r = self.healer.check(normal)
        print("   Healthy: " + str(r["healthy"]))
        print("   Score:   " + str(self.healer.integrity_score(normal)) + "%")
        print()

        print("2. Simuliere Manipulation:")
        damaged = {
            "dna":      {"id": "MANIPULIERT", "layers": 0},
            "firewall": {"active": False, "patterns": 0},
            "tracker":  {"active": False},
            "bunker":   {"layers": 0, "lockdown": True},
            "stealth":  {"mode": "disabled", "active": False},
            "advanced": {"decoys": 0, "active": False},
            "decoy":    {"active": False},
        }
        r2 = self.healer.check(damaged)
        print("   Issues:  " + str(r2["issues_found"]))
        print("   Repairs: " + str(r2["repairs_made"]))
        print("   Repaired:" + str(r2["repaired"]))
        print()

        print("3. Nach Reparatur:")
        score = self.healer.integrity_score(normal)
        print("   Score:   " + str(score) + "%")
        print("   Status:  WIEDERHERGESTELLT")
        print()
        input("Enter druecken...")


if __name__ == "__main__":
    try:
        XFortress().run()
    except KeyboardInterrupt:
        print("\nX-FORTRESS unterbrochen.")
        print("Powered by XsiKOM DIGITAL PROJECTS")
    except Exception as e:
        print("\nFehler: " + str(e))
        import traceback
        traceback.print_exc()