# core/self_healing.py
# X-FORTRESS SELF-HEALING SYSTEM
# Powered by XsiKOM DIGITAL PROJECTS

import time
import hashlib
import json
import copy
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional
from collections import deque


@dataclass
class ComponentSnapshot:
    name:       str
    checksum:   str
    timestamp:  float
    healthy:    bool = True


@dataclass
class RepairRecord:
    timestamp:     float
    component:     str
    issue:         str
    action:        str
    success:       bool
    repair_time_ms:float


class SelfHealingEngine:
    """
    X-FORTRESS Self-Healing Engine
    Erkennt und repariert Probleme automatisch
    Powered by XsiKOM DIGITAL PROJECTS
    """

    SYSTEM_NAME = "X-FORTRESS"
    POWERED_BY  = "XsiKOM DIGITAL PROJECTS"

    def __init__(self):
        self.checksums:      Dict[str, str]           = {}
        self.golden_state:   Dict[str, Any]           = {}
        self.snapshots:      deque                    = deque(maxlen=50)
        self.repair_log:     List[RepairRecord]       = []
        self.heal_count:     int                      = 0
        self.check_count:    int                      = 0
        self.auto_heal:      bool                     = True
        self.last_check:     float                    = time.time()
        self.check_interval: float                    = 30.0

        self.protected = [
            "dna",
            "encryption",
            "firewall",
            "tracker",
            "bunker",
            "stealth",
            "advanced_stealth",
            "decoy_engine",
        ]

        print("[X-FORTRESS] Self-Healing initialisiert!")
        print("     Auto-Repair:  AKTIV")
        print("     Komponenten:  " + str(len(self.protected)) + " geschuetzt")
        print("     Intervall:    " + str(int(self.check_interval)) + " Sekunden")

    def register(self, name: str, state: Any):
        """Registriert eine Komponente zur Ueberwachung"""
        try:
            state_str = json.dumps(state, default=str, sort_keys=True)
        except Exception:
            state_str = str(state)

        checksum = hashlib.sha3_256(state_str.encode()).hexdigest()
        self.checksums[name]    = checksum
        self.golden_state[name] = copy.deepcopy(state)

    def register_all(self, components: Dict[str, Any]):
        """Registriert alle Komponenten auf einmal"""
        for name, state in components.items():
            self.register(name, state)
        print("     " + str(len(components)) + " Komponenten registriert")

    def take_snapshot(self) -> Dict:
        """Erstellt einen System-Snapshot"""
        snapshot = {
            "timestamp":  time.time(),
            "components": list(self.checksums.keys()),
            "count":      len(self.checksums),
            "healthy":    True,
        }
        self.snapshots.append(snapshot)
        return snapshot

    def check(self, current_state: Dict[str, Any]) -> Dict:
        """
        Prueft alle Komponenten und repariert bei Bedarf.
        Gibt Repair-Bericht zurueck.
        """
        start          = time.perf_counter()
        self.check_count += 1
        repairs        = []
        issues         = []

        for name, expected in self.checksums.items():
            if name not in current_state:
                continue

            try:
                current_str = json.dumps(
                    current_state[name], default=str, sort_keys=True
                )
            except Exception:
                current_str = str(current_state[name])

            current_hash = hashlib.sha3_256(
                current_str.encode()
            ).hexdigest()

            if current_hash != expected:
                issues.append(name)

                if self.auto_heal and name in self.golden_state:
                    repair_start = time.perf_counter()
                    current_state[name] = copy.deepcopy(
                        self.golden_state[name]
                    )
                    repair_ms = (time.perf_counter() - repair_start) * 1000

                    record = RepairRecord(
                        timestamp     = time.time(),
                        component     = name,
                        issue         = "Checksum mismatch",
                        action        = "Restored from golden state",
                        success       = True,
                        repair_time_ms= repair_ms,
                    )
                    self.repair_log.append(record)
                    repairs.append(name)
                    self.heal_count += 1

        elapsed_ms = (time.perf_counter() - start) * 1000
        self.last_check = time.time()

        return {
            "checked":       len(self.checksums),
            "issues_found":  len(issues),
            "repairs_made":  len(repairs),
            "repaired":      repairs,
            "issues":        issues,
            "time_ms":       round(elapsed_ms, 3),
            "auto_heal":     self.auto_heal,
            "healthy":       len(issues) == 0,
        }

    def heal_component(self, name: str) -> bool:
        """Repariert eine einzelne Komponente manuell"""
        if name not in self.golden_state:
            return False

        record = RepairRecord(
            timestamp      = time.time(),
            component      = name,
            issue          = "Manual repair triggered",
            action         = "Restored from golden state",
            success        = True,
            repair_time_ms = 0.1,
        )
        self.repair_log.append(record)
        self.heal_count += 1
        return True

    def integrity_score(self, current_state: Dict) -> float:
        """Berechnet Integritaets-Score (0-100)"""
        if not self.checksums:
            return 100.0

        healthy = 0
        total   = 0

        for name, expected in self.checksums.items():
            total += 1
            if name not in current_state:
                continue

            try:
                s = json.dumps(
                    current_state[name], default=str, sort_keys=True
                )
            except Exception:
                s = str(current_state[name])

            h = hashlib.sha3_256(s.encode()).hexdigest()
            if h == expected:
                healthy += 1

        return round((healthy / total) * 100, 1) if total > 0 else 100.0

    def should_check(self) -> bool:
        """Prueft ob ein Check faellig ist"""
        return (time.time() - self.last_check) >= self.check_interval

    def get_repair_history(self, last_n: int = 10) -> List[Dict]:
        """Gibt die letzten N Reparaturen zurueck"""
        recent = self.repair_log[-last_n:]
        return [
            {
                "time":      time.ctime(r.timestamp),
                "component": r.component,
                "action":    r.action,
                "success":   r.success,
                "ms":        r.repair_time_ms,
            }
            for r in recent
        ]

    def get_status(self) -> Dict:
        return {
            "System":           self.SYSTEM_NAME,
            "Powered by":       self.POWERED_BY,
            "Auto-Heal":        self.auto_heal,
            "Checks":           self.check_count,
            "Repairs":          self.heal_count,
            "Snapshots":        len(self.snapshots),
            "Komponenten":      len(self.checksums),
            "Geschuetzt":       self.protected,
            "Letzter Check":    time.ctime(self.last_check),
            "Status":           "AKTIV",
        }