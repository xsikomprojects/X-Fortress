# core/stealth_engine.py
"""
X-FORTRESS STEALTH ENGINE
Angreifer bemerkt die Ueberwachung nicht
Powered by XsiKOM DIGITAL PROJECTS
"""

import time
import random
import hashlib
from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class StealthProfile:
    aggression:        float
    noise_level:       float
    deception_strength:float
    efficiency_mode:   bool


class StealthEngine:
    """
    X-FORTRESS Stealth Engine
    Macht die Verteidigung unsichtbar
    Powered by XsiKOM DIGITAL PROJECTS
    """

    SYSTEM_NAME = "X-FORTRESS"
    POWERED_BY  = "XsiKOM DIGITAL PROJECTS"

    def __init__(self):
        self.active          = True
        self.noise_history   = []
        self.request_count   = 0
        self.deception_count = 0

        self.profiles = {
            "low":      StealthProfile(0.1, 0.85, 0.80, True),
            "medium":   StealthProfile(0.4, 0.75, 0.85, True),
            "high":     StealthProfile(0.7, 0.60, 0.92, False),
            "critical": StealthProfile(0.9, 0.40, 1.00, False),
        }
        self.current = self.profiles["low"]

        print(f"  [X-FORTRESS] Stealth Engine initialisiert!")
        print(f"     Stealth Mode: MAXIMUM")
        print(f"     Noise Engine: AKTIV")

    def adapt(self, threat_level: str):
        """Passt Stealth-Profil an Bedrohungslevel an"""
        mapping = {
            "SAFE":            "low",
            "LOW":             "low",
            "MEDIUM":          "medium",
            "HIGH":            "high",
            "CRITICAL":        "critical",
            "FORTRESS_BREACH": "critical",
        }
        key = mapping.get(threat_level, "medium")
        self.current = self.profiles[key]

    def generate_response(
        self, threat_level: str, request: Dict
    ) -> Dict:
        """
        Generiert eine täuschende Antwort.
        Angreifer denkt alles ist normal.
        """
        self.adapt(threat_level)
        self.request_count += 1

        if threat_level in ("SAFE", "LOW"):
            return self._zero_delay_response(request)
        else:
            return self._deceptive_response(request, threat_level)

    def _zero_delay_response(self, request: Dict) -> Dict:
        """Extrem schnelle Antwort für normale Requests"""
        delay = random.randint(8, 35)
        self.noise_history.append(delay)
        return {
            "status":    200,
            "body":      {"status": "ok"},
            "delay_ms":  delay,
            "stealth":   "zero_delay",
        }

    def _deceptive_response(
        self, request: Dict, threat_level: str
    ) -> Dict:
        """Täuschende Antwort für Angreifer"""
        self.deception_count += 1
        path  = request.get("path", "").lower()
        delay = self._natural_delay()

        if any(x in path for x in ["login", "admin", "wp-"]):
            return self._fake_login_response(delay)
        elif any(x in path for x in [".env", "config", "secret", "password"]):
            return self._fake_file_response(delay)
        elif any(x in path for x in ["sql", "query", "database"]):
            return self._fake_sql_response(delay)
        else:
            return self._generic_response(delay)

    def _fake_login_response(self, delay: int) -> Dict:
        return {
            "status":  200,
            "body": {
                "success": True,
                "token":   "fake_token_xsikom_" + str(random.randint(10000, 99999)),
                "user":    random.choice(["admin", "root", "backup"]),
                "message": "Login successful",
            },
            "delay_ms": delay,
            "stealth":  "fake_login",
        }

    def _fake_file_response(self, delay: int) -> Dict:
        return {
            "status": 200,
            "body":   (
                "DB_PASSWORD=FakeDecoyPass2025!\n"
                "API_KEY=sk-fake-xsikom-decoy-key\n"
                "SECRET=FAKE_SECRET_DO_NOT_USE\n"
            ),
            "delay_ms": delay,
            "stealth":  "fake_file",
        }

    def _fake_sql_response(self, delay: int) -> Dict:
        return {
            "status": 200,
            "body": {
                "rows": random.randint(5, 50),
                "data": [
                    {"id": 1, "user": "admin", "hash": "5f4dcc3b5aa765d61d8327deb882cf99"},
                    {"id": 2, "user": "root",  "hash": "e10adc3949ba59abbe56e057f20f883e"},
                ]
            },
            "delay_ms": delay,
            "stealth":  "fake_sql",
        }

    def _generic_response(self, delay: int) -> Dict:
        responses = [
            {"status": 200, "body": {"message": "OK"}},
            {"status": 404, "body": {"error": "Not found"}},
            {"status": 500, "body": {"error": "Internal error"}},
        ]
        r = random.choice(responses)
        r["delay_ms"] = delay
        r["stealth"]  = "generic"
        return r

    def _natural_delay(self) -> int:
        """Erzeugt natürlich wirkende Verzögerungen"""
        base  = random.randint(80, 300)
        noise = random.randint(0, 800)
        total = base + noise
        self.noise_history.append(total)
        if len(self.noise_history) > 100:
            self.noise_history.pop(0)
        return total

    def get_status(self) -> Dict:
        avg = (
            sum(self.noise_history) / len(self.noise_history)
            if self.noise_history else 0
        )
        return {
            "System":         self.SYSTEM_NAME,
            "Powered by":     self.POWERED_BY,
            "Stealth":        "MAXIMUM",
            "Requests":       self.request_count,
            "Deceptions":     self.deception_count,
            "Avg Delay ms":   f"{avg:.1f}",
            "Status":         "AKTIV",
        }