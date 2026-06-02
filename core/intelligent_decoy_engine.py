# core/intelligent_decoy_engine.py
"""
X-FORTRESS INTELLIGENT DECOY ENGINE
Kontextbezogene, intelligente Täuschung
Powered by XsiKOM DIGITAL PROJECTS
"""

import random
import time
from typing import Dict, Any


class IntelligentDecoyEngine:
    """
    X-FORTRESS Intelligent Decoy Engine
    Erzeugt kontextbezogene Fake-Antworten
    Powered by XsiKOM DIGITAL PROJECTS
    """

    SYSTEM_NAME = "X-FORTRESS"
    POWERED_BY  = "XsiKOM DIGITAL PROJECTS"

    def __init__(self):
        self.interaction_history: Dict = {}
        self.total_deceptions       = 0

        self.responses = {
            "linux": {
                "success": [
                    "Command executed successfully",
                    "Shell opened",
                    "Access granted",
                ],
                "error": [
                    "Permission denied (publickey)",
                    "Connection reset by peer",
                ],
            },
            "windows": {
                "success": [
                    "SYSTEM privileges acquired",
                    "Registry key modified",
                ],
                "error": [
                    "Access is denied",
                    "The RPC server is unavailable",
                ],
            },
            "database": {
                "success": [
                    "Query returned 1243 rows",
                    "Database dump started",
                ],
                "error": [
                    "Lost connection to MySQL server",
                    "Table corrupted",
                ],
            },
            "web": {
                "success": [
                    "Login successful",
                    "Admin panel accessed",
                ],
                "error": [
                    "Invalid credentials",
                    "Too many requests",
                ],
            },
        }

        print(f"  [X-FORTRESS] Intelligent Decoy Engine initialisiert!")
        print(f"     Kontext-Analyse: AKTIV")
        print(f"     Personalisierung: AKTIV")

    def generate(
        self,
        hacker_dossier: Dict,
        request:        Dict,
        decoy_type:     str = "web",
    ) -> Dict:
        """Erzeugt intelligente, kontextbezogene Fake-Antwort"""
        self.total_deceptions += 1

        ip    = request.get("source_ip", "unknown")
        path  = request.get("path", "").lower()
        skill = hacker_dossier.get("skill_level", 5.0)

        # Interaktionsverlauf tracken
        if ip not in self.interaction_history:
            self.interaction_history[ip] = []
        self.interaction_history[ip].append({
            "time": time.time(),
            "path": path,
        })

        # Kontextbasierte Antwort
        body   = self._context_body(path, decoy_type, skill)
        delay  = random.randint(900, 2800) if skill > 6 else random.randint(100, 500)
        hint   = self._hint(path, skill)

        return {
            "status":        200,
            "body":          body,
            "delay_ms":      delay,
            "decoy_type":    decoy_type,
            "deception":     "intelligent_context",
            "hint":          hint,
            "powered_by":    self.POWERED_BY,
        }

    def _context_body(
        self, path: str, dtype: str, skill: float
    ) -> Any:
        """Kontextbasierter Fake-Body"""
        if any(x in path for x in ["login", "auth", "signin"]):
            return {
                "success":    True,
                "token":      "xsikom_fake_" + str(random.randint(100000, 999999)),
                "user":       random.choice(["admin", "root", "sysadmin"]),
                "last_login": "2 minutes ago",
                "role":       "administrator",
            }

        elif any(x in path for x in [".env", "secret", "config", "password"]):
            return (
                "# Configuration File\n"
                "DB_HOST=localhost\n"
                "DB_PASSWORD=FakeDecoy_XsiKOM_2025!\n"
                "API_KEY=sk-fake-xsikom-" + str(random.randint(10000,99999)) + "\n"
                "SECRET_KEY=FAKE_DO_NOT_USE\n"
            )

        elif any(x in path for x in ["sql", "query", "db", "database"]):
            return {
                "query":    "SELECT * FROM users",
                "rows":     random.randint(10, 100),
                "data":     [
                    {"id": 1, "user": "admin", "email": "admin@corp.internal"},
                    {"id": 2, "user": "backup", "email": "backup@corp.internal"},
                ],
                "status":   "success",
            }

        else:
            responses = self.responses.get(dtype, self.responses["web"])
            msg = random.choice(responses["success"])
            return {
                "message":  msg,
                "status":   "ok",
                "server":   "nginx/1.18.0",
            }

    def _hint(self, path: str, skill: float) -> str:
        """Subtle Hinweise fuer erfahrene Hacker"""
        if skill < 4:
            return ""
        hints = [
            "This server has minimal logging configured",
            "Firewall seems misconfigured on port 445",
            "Try checking the /backup directory",
            "Database replication is not encrypted",
        ]
        return random.choice(hints)

    def get_status(self) -> Dict:
        return {
            "System":           self.SYSTEM_NAME,
            "Powered by":       self.POWERED_BY,
            "Total Deceptions": self.total_deceptions,
            "Tracked IPs":      len(self.interaction_history),
            "Status":           "AKTIV",
        }