# core/bunker_shield.py
# X-FORTRESS BUNKER SHIELD
# Powered by XsiKOM DIGITAL PROJECTS

import time
import secrets
import hashlib
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Callable
from enum import Enum


class BunkerLayer(Enum):
    OUTER_PERIMETER     = 1
    FIREWALL_MOAT       = 2
    AUTHENTICATION_WALL = 3
    ENCRYPTION_VAULT    = 4
    AI_GUARDIAN         = 5
    HONEYPOT_MAZE       = 6
    CORE_SANCTUM        = 7


class BunkerStatus(Enum):
    GREEN  = "NORMAL"
    YELLOW = "ERHOEHT"
    ORANGE = "HOCH"
    RED    = "KRITISCH"
    BLACK  = "LOCKDOWN"


@dataclass
class LayerStatus:
    layer:           BunkerLayer
    integrity:       float          = 100.0
    active_threats:  int            = 0
    blocked_attacks: int            = 0
    last_breach:     Optional[float]= None
    is_locked:       bool           = False


class BunkerShield:

    SYSTEM_NAME = "X-FORTRESS"
    POWERED_BY  = "XsiKOM DIGITAL PROJECTS"

    HONEYPOT_PATHS = [
        "/admin/login", "/wp-admin", "/phpmyadmin",
        "/.env", "/backup", "/secrets", "/config",
        "/.git", "/wp-login.php", "/debug", "/console",
    ]

    def __init__(self):
        self.status          = BunkerStatus.GREEN
        self.layers          = {}
        self.breach_log      = []
        self.lockdown        = False
        self.session_tokens  = {}
        self.alert_callbacks = []
        self.bunker_secret   = secrets.token_hex(128)
        self.secret_time     = time.time()

        self._init_layers()
        self.honeypot_data = self._create_honeypot()

        print("[X-FORTRESS] Bunker Shield initialisiert!")
        print("     7 Verteidigungsschichten aktiv")
        print("     Honeypot-Labyrinth: BEREIT")
        print("     Status: " + self.status.value)

    def _init_layers(self):
        for layer in BunkerLayer:
            self.layers[layer] = LayerStatus(layer=layer)

    def _create_honeypot(self):
        return {
            "fake_credentials": [
                {"user": "admin",  "pass": "FakePass2025!"},
                {"user": "root",   "pass": "R00tFake2025"},
                {"user": "backup", "pass": "BackupFake99"},
            ],
            "fake_api_keys": [
                "sk-fake-xsikom-" + secrets.token_hex(16),
                "api-fake-" + secrets.token_hex(12),
            ],
            "fake_files": [
                "/secrets/passwords.txt",
                "/backup/database.sql",
            ],
            "fake_db": {
                "users":   "-- HONEYPOT --",
                "secrets": "-- ALL FAKE --",
            },
        }

    def incoming_request(self, request):
        result = {
            "allowed":            True,
            "layers_passed":      [],
            "layers_failed":      [],
            "alerts":             [],
            "honeypot_triggered": False,
            "honeypot_data":      None,
        }

        self._rotate_secret()

        # Layer 1
        ok, detail = self._layer1(request)
        if ok:
            result["layers_passed"].append("L1")
        else:
            result["layers_failed"].append("L1")
            result["allowed"] = False
            result["alerts"].append(detail)
            self._record_breach(BunkerLayer.OUTER_PERIMETER, request)
            return result

        # Layer 2
        ok, detail = self._layer2(request)
        if ok:
            result["layers_passed"].append("L2")
        else:
            result["layers_failed"].append("L2")
            result["allowed"] = False
            result["alerts"].append(detail)
            self._record_breach(BunkerLayer.FIREWALL_MOAT, request)
            return result

        # Layer 3
        ok, detail = self._layer3(request)
        if ok:
            result["layers_passed"].append("L3")
        else:
            result["layers_failed"].append("L3")
            result["allowed"] = False
            result["alerts"].append(detail)
            self._record_breach(BunkerLayer.AUTHENTICATION_WALL, request)
            return result

        # Layer 4
        ok, detail = self._layer4(request)
        if ok:
            result["layers_passed"].append("L4")
        else:
            result["layers_failed"].append("L4")
            result["allowed"] = False
            result["alerts"].append(detail)
            self._record_breach(BunkerLayer.ENCRYPTION_VAULT, request)
            return result

        # Layer 5
        ok, detail, score = self._layer5(request)
        if ok:
            result["layers_passed"].append("L5")
        else:
            result["layers_failed"].append("L5")
            result["allowed"] = False
            result["alerts"].append(detail)
            self._record_breach(BunkerLayer.AI_GUARDIAN, request)
            return result

        # Layer 6 - Honeypot
        is_hp, detail = self._layer6(request)
        if is_hp:
            result["honeypot_triggered"] = True
            result["honeypot_data"]      = self._honeypot_response(request)
            result["layers_passed"].append("L6_HONEYPOT")
            result["alerts"].append("Hacker in Honeypot gelockt!")
            self._record_breach(BunkerLayer.HONEYPOT_MAZE, request)
            return result
        result["layers_passed"].append("L6")

        # Layer 7
        ok, detail = self._layer7(request)
        if ok:
            result["layers_passed"].append("L7")
        else:
            result["layers_failed"].append("L7")
            result["allowed"] = False
            result["alerts"].append(detail)
            self._record_breach(BunkerLayer.CORE_SANCTUM, request)
            self._lockdown("Core-Breach")
            return result

        return result

    def _layer1(self, r):
        if self.lockdown:
            return False, "LOCKDOWN AKTIV"
        if not r.get("source_ip"):
            return False, "Keine Quell-IP"
        if r.get("size", 0) > 10_000_000:
            self.layers[BunkerLayer.OUTER_PERIMETER].blocked_attacks += 1
            return False, "Payload zu gross"
        return True, "OK"

    def _layer2(self, r):
        port    = r.get("port", 0)
        allowed = {80, 443, 8080, 8443, 0}
        if port not in allowed:
            self.layers[BunkerLayer.FIREWALL_MOAT].blocked_attacks += 1
            return False, "Port " + str(port) + " blockiert"
        return True, "OK"

    def _layer3(self, r):
        path = r.get("path", "/")

        # Honeypot-Pfade passieren Layer 3
        # damit sie Layer 6 erreichen koennen
        for hp in self.HONEYPOT_PATHS:
            if hp in path.lower():
                return True, "Honeypot-Pfad erkannt"

        # Oeffentliche Pfade
        public = {"/", "/health", "/status", "/public", "/api/public"}
        if path in public:
            return True, "Oeffentlicher Pfad"

        # Auth-Token pruefen
        token = r.get("auth_token", "")
        if not token:
            self.layers[BunkerLayer.AUTHENTICATION_WALL].blocked_attacks += 1
            return False, "Kein Auth-Token"

        if token in self.session_tokens:
            s = self.session_tokens[token]
            if time.time() - s.get("created", 0) > 3600:
                del self.session_tokens[token]
                return False, "Token abgelaufen"
            return True, "Authentifiziert"

        self.layers[BunkerLayer.AUTHENTICATION_WALL].blocked_attacks += 1
        return False, "Ungültiges Token"

    def _layer4(self, r):
        if r.get("contains_sensitive") and not r.get("encrypted"):
            return False, "Sensible Daten unverschluesselt"
        return True, "OK"

    def _layer5(self, r):
        risk    = 0.0
        payload = r.get("payload", "")
        if payload:
            bad = [
                "eval", "exec", "system", "shell",
                "SELECT", "UNION", "DROP", "script",
            ]
            for b in bad:
                if b.lower() in payload.lower():
                    risk += 15
        if risk > 60:
            self.layers[BunkerLayer.AI_GUARDIAN].blocked_attacks += 1
            return False, "KI-Risiko: " + str(risk), risk
        return True, "OK", risk

    def _layer6(self, r):
        path    = r.get("path", "").lower()
        payload = r.get("payload", "").lower()

        for hp in self.HONEYPOT_PATHS:
            if hp in path:
                return True, "Honeypot-Pfad: " + path

        for cred in self.honeypot_data["fake_credentials"]:
            if cred["user"] in payload:
                return True, "Honeypot-Credentials"

        return False, "Kein Honeypot"

    def _layer7(self, r):
        challenge = r.get("core_challenge", "")
        if not challenge:
            return True, "Standard-Zugriff"
        expected = hashlib.sha3_256(
            (self.bunker_secret + challenge).encode()
        ).hexdigest()
        if r.get("core_response", "") == expected:
            return True, "Core gewaehrt"
        return False, "Core fehlgeschlagen"

    def _honeypot_response(self, r):
        path = r.get("path", "").lower()
        if "password" in path or "secret" in path:
            return {"data": self.honeypot_data["fake_credentials"]}
        elif "api" in path or "key" in path:
            return {"data": self.honeypot_data["fake_api_keys"]}
        elif "database" in path or "sql" in path:
            return {"data": self.honeypot_data["fake_db"]}
        return {"data": "Keep looking... (you are being tracked)"}

    def _record_breach(self, layer, r):
        ls             = self.layers[layer]
        ls.last_breach  = time.time()
        ls.active_threats += 1
        ls.integrity    = max(0.0, ls.integrity - 5.0)
        self.breach_log.append({
            "time":  time.time(),
            "layer": layer.name,
            "ip":    r.get("source_ip", "unknown"),
        })
        self._update_status()

    def _update_status(self):
        threats   = sum(l.active_threats for l in self.layers.values())
        integrity = min(l.integrity for l in self.layers.values())
        if self.lockdown:
            self.status = BunkerStatus.BLACK
        elif threats > 20 or integrity < 30:
            self.status = BunkerStatus.RED
        elif threats > 10 or integrity < 60:
            self.status = BunkerStatus.ORANGE
        elif threats > 3  or integrity < 80:
            self.status = BunkerStatus.YELLOW
        else:
            self.status = BunkerStatus.GREEN

    def _lockdown(self, reason):
        self.lockdown = True
        self.status   = BunkerStatus.BLACK
        for ls in self.layers.values():
            ls.is_locked = True

    def _rotate_secret(self):
        if time.time() - self.secret_time > 300:
            self.bunker_secret = secrets.token_hex(128)
            self.secret_time   = time.time()

    def create_session(self, user_id):
        token = secrets.token_hex(64)
        self.session_tokens[token] = {
            "user_id": user_id,
            "created": time.time(),
        }
        return token

    def self_repair(self):
        for ls in self.layers.values():
            ls.integrity      = min(100.0, ls.integrity + 10.0)
            ls.active_threats = max(0, ls.active_threats - 1)
        self._update_status()

    def lift_lockdown(self, key):
        expected = hashlib.sha3_512(
            (self.bunker_secret + "ADMIN").encode()
        ).hexdigest()
        if key == expected:
            self.lockdown = False
            for ls in self.layers.values():
                ls.is_locked = False
            self._update_status()
            return True
        return False

    def get_status(self):
        return {
            "System":     self.SYSTEM_NAME,
            "Powered by": self.POWERED_BY,
            "Status":     self.status.value,
            "Lockdown":   self.lockdown,
            "Schichten":  {
                layer.name: {
                    "Integritaet": str(ls.integrity) + "%",
                    "Bedrohungen": ls.active_threats,
                    "Blockiert":   ls.blocked_attacks,
                    "Gesperrt":    ls.is_locked,
                }
                for layer, ls in self.layers.items()
            },
            "Breach-Log": len(self.breach_log),
            "Sessions":   len(self.session_tokens),
        }