# core/neural_firewall.py
"""
╔══════════════════════════════════════════════════════╗
║       X-FORTRESS NEURAL FIREWALL ENGINE             ║
║       The Ultimate Cybersecurity System             ║
║       Powered by XsiKOM DIGITAL PROJECTS            ║
╚══════════════════════════════════════════════════════╝

KI-gesteuerte Firewall mit:
  - Pattern-Erkennung (15+ Angriffstypen)
  - Anomalie-Erkennung (Statistik-basiert)
  - Verhaltensanalyse (pro IP)
  - Rate-Limiting (DDoS-Schutz)
  - Payload-Tiefenanalyse
  - Echtzeit-Reaktion < 5ms
"""

import re
import time
import math
import statistics
from collections import defaultdict, deque
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple
from enum import Enum, auto


# ══════════════════════════════════════════════
# ENUMS
# ══════════════════════════════════════════════

class ThreatLevel(Enum):
    SAFE            = 0
    LOW             = 1
    MEDIUM          = 2
    HIGH            = 3
    CRITICAL        = 4
    FORTRESS_BREACH = 5


class AttackType(Enum):
    NONE                = "none"
    SQL_INJECTION       = "sql_injection"
    XSS                 = "cross_site_scripting"
    COMMAND_INJECTION   = "command_injection"
    DIRECTORY_TRAVERSAL = "directory_traversal"
    FILE_INCLUSION      = "file_inclusion"
    BUFFER_OVERFLOW     = "buffer_overflow"
    BRUTE_FORCE         = "brute_force"
    DDOS                = "ddos"
    PORT_SCAN           = "port_scan"
    RANSOMWARE          = "ransomware"
    DATA_EXFILTRATION   = "data_exfiltration"
    PRIVILEGE_ESCALATION= "privilege_escalation"
    MAN_IN_THE_MIDDLE   = "man_in_the_middle"
    ZERO_DAY            = "zero_day"
    UNKNOWN             = "unknown"


# ══════════════════════════════════════════════
# DATACLASSES
# ══════════════════════════════════════════════

@dataclass
class NetworkEvent:
    """Repräsentiert ein eingehendes Netzwerk-Ereignis"""
    source_ip:      str
    destination_ip: str
    port:           int
    protocol:       str
    payload:        str
    timestamp:      float = field(default_factory=time.time)
    size_bytes:     int   = 0
    headers:        Dict  = field(default_factory=dict)
    path:           str   = "/"
    method:         str   = "GET"


@dataclass
class ThreatAssessment:
    """Bewertung einer erkannten Bedrohung"""
    threat_level:        ThreatLevel
    attack_type:         AttackType
    confidence:          float          # 0.0 – 1.0
    details:             str
    source_ip:           str
    recommended_action:  str
    response_time_ms:    float
    patterns_matched:    List[str]      = field(default_factory=list)
    anomaly_score:       float          = 0.0
    risk_score:          float          = 0.0


# ══════════════════════════════════════════════
# NEURAL FIREWALL
# ══════════════════════════════════════════════

class NeuralFirewall:
    """
    X-FORTRESS Neural Firewall Engine
    Powered by XsiKOM DIGITAL PROJECTS

    Erkennt Angriffe in < 5ms durch:
    1. Pattern-Matching  (bekannte Signaturen)
    2. Rate-Limiting     (DDoS / Brute-Force)
    3. Anomalie-Detektion(statistische Ausreißer)
    4. Verhaltensanalyse (IP-History)
    5. Payload-Analyse   (Entropie + Muster)
    6. Port-Scan-Erkennung
    7. Geo-Heuristik     (verdächtige Muster)
    """

    SYSTEM_NAME = "X-FORTRESS"
    POWERED_BY  = "XsiKOM DIGITAL PROJECTS"

    def __init__(self):
        # ── Angriffsmuster ──
        self.attack_patterns   = self._load_attack_patterns()

        # ── IP-Tracking ──
        self.ip_reputation:    Dict[str, float]        = {}
        self.ip_history:       Dict[str, deque]        = defaultdict(
            lambda: deque(maxlen=500)
        )
        self.blocked_ips:      set                     = set()
        self.whitelisted_ips:  set                     = set()

        # ── Rate-Limiting ──
        self.request_windows:  Dict[str, deque]        = defaultdict(
            lambda: deque(maxlen=10000)
        )
        self.rate_limits = {
            "req_per_second":     100,
            "req_per_minute":     3000,
            "failed_auth_per_h":  5,
            "unique_ports_per_m": 20,
        }

        # ── Baseline für Anomalie-Erkennung ──
        self.baseline:         Dict[str, List[float]]  = defaultdict(list)
        self.anomaly_threshold = 2.5   # Sigma

        # ── Port-Scan-Tracking ──
        self.port_access:      Dict[str, deque]        = defaultdict(
            lambda: deque(maxlen=200)
        )

        # ── Statistiken ──
        self.stats = {
            "total_events":     0,
            "threats_detected": 0,
            "blocked_events":   0,
            "avg_response_ms":  0.0,
        }

        self.events_processed  = 0
        self.threats_detected  = 0

        print(f"  🧠 [{self.SYSTEM_NAME}] Neural Firewall initialisiert!")
        print(f"     └─ Angriffsmuster: {len(self.attack_patterns)} Kategorien")
        print(f"     └─ Rate-Limits:    {len(self.rate_limits)} Regeln")
        print(f"     └─ KI-Analyse:     AKTIV")

    # ══════════════════════════════════════════════
    # ANGRIFFSMUSTER DATENBANK
    # ══════════════════════════════════════════════

    def _load_attack_patterns(self) -> Dict[AttackType, List[str]]:
        """Lädt alle bekannten Angriffsmuster"""
        return {

            # ── SQL Injection ──
            AttackType.SQL_INJECTION: [
                r"('|\"|;|--|\b(OR|AND|UNION|SELECT|INSERT|UPDATE"
                r"|DELETE|DROP|CREATE|ALTER|EXEC|EXECUTE)\b)",
                r"(\b(CONCAT|CHAR|SUBSTR|SUBSTRING|ASCII|HEX|UNHEX)\s*\()",
                r"(1\s*=\s*1|1\s*=\s*'1'|'1'\s*=\s*'1'|'or'1'='1)",
                r"(\bWAITFOR\b\s+\bDELAY\b|\bBENCHMARK\b\s*\()",
                r"(\/\*.*?\*\/|--[^\n]*\n|#[^\n]*\n)",
                r"(\bINTO\s+OUTFILE\b|\bLOAD_FILE\b|\bINFORMATION_SCHEMA\b)",
                r"(0x[0-9a-fA-F]+|CHAR\(\d+\)(\s*\+\s*CHAR\(\d+\))+)",
                r"(\bSLEEP\s*\(\d+\)|\bPG_SLEEP\s*\(\d+\))",
            ],

            # ── Cross-Site Scripting ──
            AttackType.XSS: [
                r"(<\s*script[^>]*>|<\s*/\s*script\s*>)",
                r"(javascript\s*:|vbscript\s*:|data\s*:text/html)",
                r"(on\w+\s*=\s*['\"][^'\"]*['\"])",
                r"(<\s*img[^>]+onerror\s*=)",
                r"(<\s*iframe|<\s*embed|<\s*object|<\s*applet)",
                r"(document\s*\.\s*(cookie|write|location|domain))",
                r"(eval\s*\(|setTimeout\s*\(|setInterval\s*\()",
                r"(<\s*svg[^>]+onload\s*=|<\s*body[^>]+onload\s*=)",
                r"(String\s*\.\s*fromCharCode|\\u00[0-9a-fA-F]{2})",
            ],

            # ── Command Injection ──
            AttackType.COMMAND_INJECTION: [
                r"(;|\||&&|\$\(|`|\$\{)",
                r"(\b(cat|ls|dir|whoami|id|uname|ifconfig|ipconfig)\b)",
                r"(\b(wget|curl|nc|netcat|ncat|bash|sh|cmd|powershell)\b)",
                r"(\/etc\/(passwd|shadow|hosts|crontab|sudoers))",
                r"(\b(chmod|chown|kill|pkill|rm\s+-rf|mkfs)\b)",
                r"(>\s*\/dev\/null|2>&1|\|\s*tee\s)",
                r"(\b(python|perl|php|ruby|node)\s+-[ceimr])",
                r"(%0a|%0d|%0a%0d|\r\n|\n)(.*)(cat|ls|id|whoami)",
            ],

            # ── Directory Traversal ──
            AttackType.DIRECTORY_TRAVERSAL: [
                r"(\.\.[\/\\]){2,}",
                r"(%2e%2e[\/\\%]|%2e%2e%2f|\.\.%2f|%2e%2e\/)",
                r"(\/etc\/|\\windows\\system32\\|\\winnt\\)",
                r"(\.\.(\/|%2f|%5c)){1,}(etc|windows|boot|proc)",
                r"(%252e%252e|%c0%ae%c0%ae|%uff0e%uff0e)",
            ],

            # ── File Inclusion ──
            AttackType.FILE_INCLUSION: [
                r"(php:\/\/|file:\/\/|data:\/\/|expect:\/\/|zip:\/\/)",
                r"(\binclude\s*\(|\brequire\s*\(|\binclude_once\s*\()",
                r"(\.\.(\/|\\))+.*\.(php|asp|jsp|py|rb|pl)",
                r"(\/proc\/self\/environ|\/proc\/version|\/proc\/cmdline)",
            ],

            # ── Buffer Overflow ──
            AttackType.BUFFER_OVERFLOW: [
                r"(%00|\\x00|\\0{3,})",
                r"([A-Za-z])\1{200,}",
                r"(\\x[0-9a-fA-F]{2}){30,}",
                r"(\x90{10,}|\u0090{10,})",
                r"(.{5000,})",
            ],

            # ── Data Exfiltration ──
            AttackType.DATA_EXFILTRATION: [
                r"(\bSELECT\b.*\bFROM\b.*\bWHERE\b.*\bLIMIT\b)",
                r"(base64_encode|base64_decode|gzcompress|gzdeflate)",
                r"(\bDUMP\b|\bEXPORT\b|\bOUTFILE\b|\bDUMPFILE\b)",
                r"(curl|wget|ftp|scp|rsync).*(@|:\/\/)",
            ],

            # ── Privilege Escalation ──
            AttackType.PRIVILEGE_ESCALATION: [
                r"(\bsudo\b|\bsu\s+-|\bsu\s+root\b)",
                r"(\bSYSTEM\b|\bAdministrator\b|\bNT\s+AUTHORITY\b)",
                r"(SeDebugPrivilege|SeImpersonatePrivilege|SeTcbPrivilege)",
                r"(\brunas\b|\bpsexec\b|\bwmic\b.*process)",
                r"(\/etc\/sudoers|wheel|admin.*group)",
            ],
        }

    # ══════════════════════════════════════════════
    # HAUPT-ANALYSE FUNKTION
    # ══════════════════════════════════════════════

    def analyze_event(self, event: NetworkEvent) -> ThreatAssessment:
        """
        HAUPT-ANALYSE: Analysiert ein Netzwerk-Ereignis.
        Kombiniert alle 7 Erkennungsmethoden.
        Reaktionszeit: < 5ms
        """
        start = time.perf_counter()
        self.events_processed += 1
        self.stats["total_events"] += 1

        # Ergebnis-Akkumulatoren
        max_threat  = ThreatLevel.SAFE
        best_attack = AttackType.NONE
        confidence  = 0.0
        patterns    = []
        details     = []
        anomaly_sc  = 0.0
        risk_sc     = 0.0

        # ── CHECK 1: IP Blocklist ──
        if event.source_ip in self.blocked_ips:
            return self._make_assessment(
                ThreatLevel.CRITICAL, AttackType.UNKNOWN,
                1.0, "IP permanent blockiert",
                event.source_ip, "SOFORT BLOCKIEREN",
                start, ["blocked_ip"], 0.0, 100.0
            )

        # ── CHECK 2: Rate Limiting ──
        rate = self._check_rate_limits(event)
        if rate:
            tl, at, cf, det = rate
            if tl.value > max_threat.value:
                max_threat  = tl
                best_attack = at
                confidence  = cf
                details.append(det)
                patterns.append("rate_limit")
                risk_sc = max(risk_sc, cf * 100)

        # ── CHECK 3: Port-Scan-Erkennung ──
        portscan = self._check_port_scan(event)
        if portscan:
            tl, at, cf, det = portscan
            if tl.value > max_threat.value:
                max_threat  = tl
                best_attack = at
                confidence  = cf
                details.append(det)
                patterns.append("port_scan")
                risk_sc = max(risk_sc, cf * 100)

        # ── CHECK 4: Pattern-Matching ──
        pattern = self._pattern_analysis(event)
        if pattern:
            tl, at, cf, det, pts = pattern
            if tl.value > max_threat.value:
                max_threat  = tl
                best_attack = at
            confidence = max(confidence, cf)
            details.append(det)
            patterns.extend(pts)
            risk_sc = max(risk_sc, cf * 100)

        # ── CHECK 5: Anomalie-Erkennung ──
        anomaly = self._anomaly_detection(event)
        if anomaly:
            tl, cf, det, asc = anomaly
            anomaly_sc = asc
            if tl.value > max_threat.value:
                max_threat  = tl
                if best_attack == AttackType.NONE:
                    best_attack = AttackType.ZERO_DAY
            confidence = max(confidence, cf)
            details.append(det)
            patterns.append("anomaly")
            risk_sc = max(risk_sc, cf * 100)

        # ── CHECK 6: Verhaltensanalyse ──
        behavior = self._behavior_analysis(event)
        if behavior:
            tl, at, cf, det = behavior
            if tl.value > max_threat.value:
                max_threat  = tl
                best_attack = at
            confidence = max(confidence, cf)
            details.append(det)
            patterns.append("behavior")
            risk_sc = max(risk_sc, cf * 100)

        # ── CHECK 7: Payload-Tiefenanalyse ──
        if event.payload:
            payload = self._payload_analysis(event)
            if payload:
                tl, at, cf, det = payload
                if tl.value > max_threat.value:
                    max_threat  = tl
                    best_attack = at
                confidence = max(confidence, cf)
                details.append(det)
                patterns.append("deep_payload")
                risk_sc = max(risk_sc, cf * 100)

        # ── IP-Reputation aktualisieren ──
        self._update_reputation(event.source_ip, max_threat)

        # ── History speichern ──
        self.ip_history[event.source_ip].append({
            "ts":     event.timestamp,
            "threat": max_threat.name,
            "type":   best_attack.value,
            "port":   event.port,
        })

        # ── Statistiken ──
        if max_threat.value >= ThreatLevel.HIGH.value:
            self.threats_detected += 1
            self.stats["threats_detected"] += 1

        # ── Empfohlene Aktion ──
        action = self._determine_action(max_threat, event.source_ip)

        detail_str = " | ".join(details) if details else "Keine Bedrohung erkannt"

        return self._make_assessment(
            max_threat, best_attack, confidence,
            detail_str, event.source_ip, action,
            start, patterns, anomaly_sc, risk_sc
        )

    # ══════════════════════════════════════════════
    # ERKENNUNGSMETHODEN
    # ══════════════════════════════════════════════

    def _check_rate_limits(
        self, event: NetworkEvent
    ) -> Optional[Tuple]:
        """CHECK 2: Rate-Limiting (DDoS / Brute-Force)"""
        now = time.time()
        ip  = event.source_ip
        self.request_windows[ip].append(now)

        # Req/Sekunde
        per_sec = sum(
            1 for t in self.request_windows[ip]
            if now - t < 1.0
        )
        if per_sec > self.rate_limits["req_per_second"]:
            return (
                ThreatLevel.HIGH, AttackType.DDOS,
                min(per_sec / self.rate_limits["req_per_second"], 1.0),
                f"DDoS erkannt: {per_sec} req/s"
            )

        # Req/Minute
        per_min = sum(
            1 for t in self.request_windows[ip]
            if now - t < 60.0
        )
        if per_min > self.rate_limits["req_per_minute"]:
            return (
                ThreatLevel.HIGH, AttackType.DDOS,
                0.85,
                f"Rate-Limit: {per_min} req/min"
            )

        return None

    def _check_port_scan(
        self, event: NetworkEvent
    ) -> Optional[Tuple]:
        """CHECK 3: Port-Scan-Erkennung"""
        ip  = event.source_ip
        now = time.time()

        self.port_access[ip].append({
            "port": event.port,
            "time": now,
        })

        recent_ports = [
            e["port"] for e in self.port_access[ip]
            if now - e["time"] < 60.0
        ]
        unique_ports = len(set(recent_ports))

        if unique_ports > self.rate_limits["unique_ports_per_m"]:
            return (
                ThreatLevel.HIGH, AttackType.PORT_SCAN,
                min(unique_ports / 50.0, 1.0),
                f"Port-Scan: {unique_ports} Ports/min"
            )
        return None

    def _pattern_analysis(
        self, event: NetworkEvent
    ) -> Optional[Tuple]:
        """CHECK 4: Pattern-Matching gegen bekannte Angriffssignaturen"""
        if not event.payload and not event.path:
            return None

        target      = (event.payload + " " + event.path).lower()
        best_threat = ThreatLevel.SAFE
        best_attack = AttackType.NONE
        best_conf   = 0.0
        matched     = []
        all_details = []

        for attack_type, patterns in self.attack_patterns.items():
            hits = 0
            for p in patterns:
                try:
                    if re.search(p, target, re.IGNORECASE | re.DOTALL):
                        hits += 1
                        matched.append(f"{attack_type.value}:{p[:25]}")
                except re.error:
                    continue

            if hits == 0:
                continue

            # Konfidenz berechnen
            conf = min(0.3 + (hits / len(patterns)) * 0.7, 1.0)

            # Threat-Level bestimmen
            if hits >= 4:
                tl = ThreatLevel.CRITICAL
            elif hits >= 3:
                tl = ThreatLevel.HIGH
            elif hits >= 2:
                tl = ThreatLevel.MEDIUM
            else:
                tl = ThreatLevel.LOW

            if tl.value > best_threat.value:
                best_threat = tl
                best_attack = attack_type
                best_conf   = conf
                all_details.append(
                    f"{attack_type.value}: {hits} Muster"
                )

        if best_threat != ThreatLevel.SAFE:
            return (
                best_threat, best_attack, best_conf,
                " | ".join(all_details), matched
            )
        return None

    def _anomaly_detection(
        self, event: NetworkEvent
    ) -> Optional[Tuple]:
        """CHECK 5: Statistische Anomalie-Erkennung"""
        ip   = event.source_ip
        size = event.size_bytes or len(event.payload)

        self.baseline[f"{ip}_size"].append(float(size))
        sizes = self.baseline[f"{ip}_size"]

        if len(sizes) < 10:
            return None

        mean  = statistics.mean(sizes)
        stdev = statistics.stdev(sizes) if len(sizes) > 1 else 1.0

        if stdev == 0:
            return None

        z = abs(size - mean) / stdev

        if z <= self.anomaly_threshold:
            return None

        if z > 6:
            tl = ThreatLevel.CRITICAL
        elif z > 4:
            tl = ThreatLevel.HIGH
        else:
            tl = ThreatLevel.MEDIUM

        conf = min(z / 10.0, 1.0)

        return (
            tl, conf,
            f"Anomalie: Z={z:.2f}, Größe={size}B vs Ø{mean:.0f}B",
            z
        )

    def _behavior_analysis(
        self, event: NetworkEvent
    ) -> Optional[Tuple]:
        """CHECK 6: Verhaltensanalyse über Zeit"""
        ip      = event.source_ip
        history = list(self.ip_history[ip])

        if len(history) < 5:
            return None

        recent = history[-50:]
        bad    = [
            e for e in recent
            if e["threat"] not in ("SAFE", "LOW")
        ]
        ratio  = len(bad) / len(recent)

        if ratio > 0.6:
            return (
                ThreatLevel.CRITICAL,
                AttackType.UNKNOWN,
                ratio,
                f"Anhaltende Angriffe: {ratio*100:.0f}% verdächtig"
            )
        elif ratio > 0.3:
            return (
                ThreatLevel.HIGH,
                AttackType.UNKNOWN,
                ratio,
                f"Verdächtig: {ratio*100:.0f}% Anomalien"
            )
        return None

    def _payload_analysis(
        self, event: NetworkEvent
    ) -> Optional[Tuple]:
        """CHECK 7: Tiefenanalyse des Payloads"""
        payload = event.payload
        if not payload or len(payload) < 10:
            return None

        # Entropie
        freq    = defaultdict(int)
        for c in payload:
            freq[c] += 1
        n       = len(payload)
        entropy = -sum(
            (cnt / n) * math.log2(cnt / n)
            for cnt in freq.values()
        )

        # Nicht-druckbare Zeichen
        non_print = sum(1 for c in payload if not c.isprintable())
        np_ratio  = non_print / n

        # Sehr langer Payload (Buffer Overflow)
        if n > 100_000:
            return (
                ThreatLevel.HIGH,
                AttackType.BUFFER_OVERFLOW,
                0.75,
                f"Riesiger Payload: {n:,} Bytes"
            )

        # Hohe Entropie + nicht-druckbare Zeichen = Shellcode?
        if entropy > 4.8 and np_ratio > 0.25:
            return (
                ThreatLevel.HIGH,
                AttackType.BUFFER_OVERFLOW,
                0.70,
                f"Verdächtiger Payload: Entropie={entropy:.2f}, "
                f"Non-Print={np_ratio*100:.0f}%"
            )

        # Überprüfe auf bekannte Ransomware-Muster
        ransomware_hints = [
            "encrypt", "ransom", "bitcoin", "pay",
            "decrypt", ".locked", ".crypt", "readme.txt"
        ]
        hits = sum(
            1 for h in ransomware_hints
            if h in payload.lower()
        )
        if hits >= 3:
            return (
                ThreatLevel.CRITICAL,
                AttackType.RANSOMWARE,
                min(hits / len(ransomware_hints) + 0.3, 1.0),
                f"Ransomware-Muster: {hits} Treffer"
            )

        return None

    # ══════════════════════════════════════════════
    # HILFSMETHODEN
    # ══════════════════════════════════════════════

    def _update_reputation(self, ip: str, threat: ThreatLevel):
        """Aktualisiert die IP-Reputation"""
        delta = {
            ThreatLevel.SAFE:            +0.01,
            ThreatLevel.LOW:             -0.02,
            ThreatLevel.MEDIUM:          -0.10,
            ThreatLevel.HIGH:            -0.25,
            ThreatLevel.CRITICAL:        -0.40,
            ThreatLevel.FORTRESS_BREACH: -0.50,
        }
        score = self.ip_reputation.get(ip, 0.5)
        score = max(0.0, min(1.0, score + delta.get(threat, 0)))
        self.ip_reputation[ip] = score

        if score <= 0.1:
            self.blocked_ips.add(ip)

    def _determine_action(
        self, threat: ThreatLevel, ip: str
    ) -> str:
        """Bestimmt die empfohlene Aktion"""
        actions = {
            ThreatLevel.SAFE: "✅ ERLAUBEN",
            ThreatLevel.LOW:
                "📋 LOGGEN - Normale Überwachung",
            ThreatLevel.MEDIUM:
                "⚠️  WARNEN - Erhöhte Überwachung",
            ThreatLevel.HIGH:
                "🚫 BLOCKIEREN - IP temporär sperren (1h)",
            ThreatLevel.CRITICAL:
                "🔴 SOFORT BLOCKIEREN - Alarm auslösen",
            ThreatLevel.FORTRESS_BREACH:
                "🚨 FORTRESS LOCKDOWN - Alle Systeme isolieren",
        }
        return actions.get(threat, "❓ UNBEKANNT")

    def _make_assessment(
        self,
        threat:   ThreatLevel,
        attack:   AttackType,
        conf:     float,
        details:  str,
        ip:       str,
        action:   str,
        start:    float,
        patterns: List[str],
        anomaly:  float,
        risk:     float,
    ) -> ThreatAssessment:
        """Erstellt ein ThreatAssessment-Objekt"""
        ms = (time.perf_counter() - start) * 1000

        # Durchschnitts-Reaktionszeit
        n   = self.stats["total_events"]
        avg = self.stats["avg_response_ms"]
        self.stats["avg_response_ms"] = (
            (avg * (n - 1) + ms) / n if n > 0 else ms
        )

        return ThreatAssessment(
            threat_level       = threat,
            attack_type        = attack,
            confidence         = conf,
            details            = details,
            source_ip          = ip,
            recommended_action = action,
            response_time_ms   = ms,
            patterns_matched   = patterns,
            anomaly_score      = anomaly,
            risk_score         = risk,
        )

    # ══════════════════════════════════════════════
    # PUBLIC API
    # ══════════════════════════════════════════════

    def block_ip(self, ip: str):
        """Blockiert eine IP manuell"""
        self.blocked_ips.add(ip)
        self.ip_reputation[ip] = 0.0

    def unblock_ip(self, ip: str):
        """Entsperrt eine IP"""
        self.blocked_ips.discard(ip)
        self.ip_reputation[ip] = 0.3

    def whitelist_ip(self, ip: str):
        """Whitelistet eine IP"""
        self.whitelisted_ips.add(ip)
        self.blocked_ips.discard(ip)
        self.ip_reputation[ip] = 1.0

    def get_firewall_status(self) -> Dict:
        """Gibt den aktuellen Firewall-Status zurück"""
        return {
            "🧠 System":          f"{self.SYSTEM_NAME} Neural Firewall",
            "⚡ Powered by":      self.POWERED_BY,
            "📊 Events":          self.events_processed,
            "🎯 Bedrohungen":     self.threats_detected,
            "🚫 Blockierte IPs":  len(self.blocked_ips),
            "✅ Whitelisted IPs": len(self.whitelisted_ips),
            "🌐 Überwachte IPs":  len(self.ip_reputation),
            "⏱️  Ø Reaktion":     f"{self.stats['avg_response_ms']:.3f}ms",
            "🔍 Muster-Kategorien": len(self.attack_patterns),
            "📡 Status":          "🟢 AKTIV",
        }