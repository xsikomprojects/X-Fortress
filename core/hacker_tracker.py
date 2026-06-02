# core/hacker_tracker.py
"""
╔══════════════════════════════════════════════════════╗
║       X-FORTRESS HACKER TRACKER ENGINE              ║
║       The Ultimate Cybersecurity System             ║
║       Powered by XsiKOM DIGITAL PROJECTS            ║
╚══════════════════════════════════════════════════════╝

Verfolgt, identifiziert und profiliert Angreifer.
Erstellt vollständige digitale Dossiers.

Features:
  - Digitale Fingerabdrücke pro Angreifer
  - Automatisches Profiling (Script Kiddie bis APT)
  - Skill-Level Bewertung (0-10)
  - Threat-Score Berechnung (0-100)
  - Tool-Erkennung (sqlmap, nmap, metasploit, etc.)
  - Gruppen-Korrelation (koordinierte Angriffe)
  - Timeline-Analyse
"""

import time
import hashlib
import json
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set
from enum import Enum


# ══════════════════════════════════════════════
# ENUMS
# ══════════════════════════════════════════════

class HackerProfile(Enum):
    SCRIPT_KIDDIE   = "Script Kiddie"
    OPPORTUNIST     = "Opportunistischer Hacker"
    PROFESSIONAL    = "Professioneller Hacker"
    APT_GROUP       = "Advanced Persistent Threat (APT)"
    STATE_ACTOR     = "Staatlicher Akteur"
    INSIDER_THREAT  = "Insider Threat"
    UNKNOWN         = "Unbekannt"


class TrackingStatus(Enum):
    ACTIVE   = "🔴 Aktiv"
    DORMANT  = "🟡 Inaktiv"
    BLOCKED  = "⛔ Blockiert"
    TRACKED  = "🕵️ Vollständig verfolgt"


# ══════════════════════════════════════════════
# DATACLASSES
# ══════════════════════════════════════════════

@dataclass
class AttackFingerprint:
    """Digitaler Fingerabdruck eines einzelnen Angriffs"""
    source_ip:       str
    attack_patterns: List[str]
    payload_hash:    str
    tools_detected:  List[str]
    timestamp:       float
    attack_type:     str
    confidence:      float


@dataclass
class HackerDossier:
    """
    Vollständiges digitales Dossier über einen Angreifer.
    Wird automatisch aufgebaut und aktualisiert.
    """
    hacker_id:        str
    profile_type:     HackerProfile
    fingerprints:     List[AttackFingerprint]
    known_ips:        Set[str]
    attack_timeline:  List[Dict]
    skill_level:      float          # 0.0 – 10.0
    threat_score:     float          # 0.0 – 100.0
    active_hours:     List[int]      # Stunden des Tages (0-23)
    preferred_attacks:List[str]
    tools_used:       Set[str]
    first_detected:   float
    last_activity:    float
    total_attempts:   int
    status:           TrackingStatus
    group_id:         Optional[str]  # Falls Teil einer Gruppe


# ══════════════════════════════════════════════
# HACKER TRACKER
# ══════════════════════════════════════════════

class HackerTracker:
    """
    X-FORTRESS Hacker Tracker Engine
    Powered by XsiKOM DIGITAL PROJECTS

    Verfolgt jeden Angreifer automatisch und
    erstellt detaillierte Dossiers.
    """

    SYSTEM_NAME = "X-FORTRESS"
    POWERED_BY  = "XsiKOM DIGITAL PROJECTS"

    def __init__(self):
        # ── Hauptdatenbanken ──
        self.dossiers:     Dict[str, HackerDossier] = {}
        self.ip_to_hacker: Dict[str, str]           = {}
        self.attack_log:   List[Dict]               = []

        # ── Gruppen-Korrelation ──
        self.attack_groups:  Dict[str, Set[str]]    = defaultdict(set)
        self.known_groups:   Dict[str, Dict]        = {}

        # ── Tool-Signaturen ──
        self.tool_signatures = self._load_tool_signatures()

        # ── Statistiken ──
        self.stats = {
            "total_tracked":    0,
            "active_hackers":   0,
            "groups_detected":  0,
            "highest_threat":   0.0,
        }

        print(f"  🕵️  [{self.SYSTEM_NAME}] Hacker Tracker initialisiert!")
        print(f"     └─ Tool-Signaturen: {len(self.tool_signatures)} Tools")
        print(f"     └─ Profiling:       AKTIV")
        print(f"     └─ Gruppen-Analyse: AKTIV")

    # ══════════════════════════════════════════════
    # TOOL-SIGNATUREN DATENBANK
    # ══════════════════════════════════════════════

    def _load_tool_signatures(self) -> Dict[str, List[str]]:
        """Bekannte Hacker-Tool Signaturen"""
        return {
            "sqlmap": [
                "sqlmap", "AND 1=1", "AND 1=2",
                "UNION ALL SELECT NULL",
                "Type: boolean-based blind",
                "Type: time-based blind",
            ],
            "nmap": [
                "nmap", "masscan", "unicornscan",
                "SYN scan", "sequential port",
                "Nmap scan report",
            ],
            "metasploit": [
                "meterpreter", "reverse_tcp",
                "bind_tcp", "staged payload",
                "windows/meterpreter",
                "linux/x86/meterpreter",
            ],
            "burp_suite": [
                "burp", "portswigger",
                "intruder attack pattern",
                "scanner insertion point",
            ],
            "hydra": [
                "hydra", "rapid auth attempts",
                "password dictionary attack",
                "parallel login attempts",
            ],
            "nikto": [
                "nikto", "web vulnerability scanner",
                "osvdb-", "server banner grabbing",
            ],
            "dirb": [
                "dirb", "gobuster", "dirbuster",
                "directory brute force",
                "sequential path enumeration",
            ],
            "wireshark": [
                "wireshark capture", "pcap",
                "network sniffing pattern",
            ],
            "john": [
                "john the ripper",
                "hash cracking attempt",
                "password hash",
            ],
            "mimikatz": [
                "mimikatz", "sekurlsa",
                "lsadump", "pass-the-hash",
                "golden ticket",
            ],
            "custom_tool": [
                "non-standard user-agent",
                "unusual timing pattern",
                "custom exploit code",
            ],
        }

    # ══════════════════════════════════════════════
    # HAUPT-TRACKING FUNKTION
    # ══════════════════════════════════════════════

    def track_attack(
        self,
        source_ip:   str,
        attack_type: str,
        payload:     str,
        confidence:  float = 0.5,
        patterns:    List[str] = None,
    ) -> HackerDossier:
        """
        HAUPTFUNKTION: Verfolgt einen Angriff.
        Erstellt oder aktualisiert das Hacker-Dossier.
        """
        now = time.time()
        patterns = patterns or []

        # ── Fingerabdruck erstellen ──
        fp = self._create_fingerprint(
            source_ip, attack_type, payload,
            confidence, patterns, now
        )

        # ── Tools erkennen ──
        tools = self._detect_tools(payload, attack_type)
        fp.tools_detected = list(tools)

        # ── Hacker identifizieren ──
        hacker_id = self._identify_hacker(source_ip, fp)

        # ── Dossier erstellen oder aktualisieren ──
        if hacker_id in self.dossiers:
            dossier = self._update_dossier(
                hacker_id, source_ip, fp,
                attack_type, tools, now
            )
        else:
            dossier = self._create_dossier(
                hacker_id, source_ip, fp,
                attack_type, tools, now
            )

        # ── Gruppen-Korrelation ──
        self._correlate_groups(hacker_id, attack_type, source_ip)

        # ── Attack-Log ──
        self.attack_log.append({
            "timestamp":   now,
            "hacker_id":   hacker_id,
            "source_ip":   source_ip,
            "attack_type": attack_type,
            "tools":       list(tools),
            "threat_score":dossier.threat_score,
            "skill_level": dossier.skill_level,
        })

        # Nur letzten 10.000 Einträge behalten
        if len(self.attack_log) > 10000:
            self.attack_log = self.attack_log[-10000:]

        # ── Statistiken ──
        self.stats["highest_threat"] = max(
            self.stats["highest_threat"],
            dossier.threat_score
        )
        self.stats["active_hackers"] = sum(
            1 for d in self.dossiers.values()
            if d.status == TrackingStatus.ACTIVE
        )

        return dossier

    # ══════════════════════════════════════════════
    # FINGERABDRUCK
    # ══════════════════════════════════════════════

    def _create_fingerprint(
        self,
        ip:          str,
        attack_type: str,
        payload:     str,
        confidence:  float,
        patterns:    List[str],
        timestamp:   float,
    ) -> AttackFingerprint:
        """Erstellt einen digitalen Fingerabdruck"""
        payload_hash = hashlib.sha3_256(
            payload.encode("utf-8", errors="ignore")
        ).hexdigest()

        return AttackFingerprint(
            source_ip       = ip,
            attack_patterns = patterns[:10],
            payload_hash    = payload_hash,
            tools_detected  = [],
            timestamp       = timestamp,
            attack_type     = attack_type,
            confidence      = confidence,
        )

    # ══════════════════════════════════════════════
    # TOOL-ERKENNUNG
    # ══════════════════════════════════════════════

    def _detect_tools(self, payload: str, attack_type: str) -> Set[str]:
        """Erkennt verwendete Hacker-Tools aus Payload und Angriffstyp"""
        detected = set()
        target   = (payload + " " + attack_type).lower()

        for tool, sigs in self.tool_signatures.items():
            for sig in sigs:
                if sig.lower() in target:
                    detected.add(tool)
                    break

        # Heuristiken
        if attack_type == "sql_injection":
            detected.add("sqlmap")
        elif attack_type == "port_scan":
            detected.add("nmap")
        elif attack_type == "brute_force":
            detected.add("hydra")

        return detected

    # ══════════════════════════════════════════════
    # HACKER-IDENTIFIKATION
    # ══════════════════════════════════════════════

    def _identify_hacker(
        self, ip: str, fp: AttackFingerprint
    ) -> str:
        """
        Identifiziert den Hacker.
        Prüft ob IP oder Fingerabdruck bekannt ist.
        """
        # Bekannte IP?
        if ip in self.ip_to_hacker:
            return self.ip_to_hacker[ip]

        # Ähnlichkeit mit bekannten Fingerabdrücken prüfen
        for hid, dossier in self.dossiers.items():
            sim = self._fingerprint_similarity(fp, dossier.fingerprints)
            if sim > 0.75:
                self.ip_to_hacker[ip] = hid
                return hid

        # Neuer Hacker
        hid = self._generate_hacker_id(ip)
        self.ip_to_hacker[ip] = hid
        self.stats["total_tracked"] += 1
        return hid

    def _generate_hacker_id(self, ip: str) -> str:
        """Generiert eine eindeutige Hacker-ID"""
        raw = f"{ip}-{time.time_ns()}"
        h   = hashlib.md5(raw.encode()).hexdigest()[:12].upper()
        return f"XHACK-{h}"

    def _fingerprint_similarity(
        self,
        new_fp:   AttackFingerprint,
        known_fps:List[AttackFingerprint],
    ) -> float:
        """Berechnet die Ähnlichkeit zwischen Fingerabdrücken"""
        if not known_fps:
            return 0.0

        max_sim = 0.0
        for fp in known_fps[-10:]:  # Nur letzte 10 prüfen
            score  = 0.0
            checks = 0

            # Gleiche Angriffsmuster?
            if fp.attack_type == new_fp.attack_type:
                score  += 0.4
                checks += 1

            # Gleiche Payload-Hashes?
            if fp.payload_hash == new_fp.payload_hash:
                score  += 0.6
                checks += 1
            elif checks > 0:
                checks += 1

            if checks > 0:
                max_sim = max(max_sim, score)

        return max_sim

    # ══════════════════════════════════════════════
    # DOSSIER MANAGEMENT
    # ══════════════════════════════════════════════

    def _create_dossier(
        self,
        hacker_id:   str,
        ip:          str,
        fp:          AttackFingerprint,
        attack_type: str,
        tools:       Set[str],
        now:         float,
    ) -> HackerDossier:
        """Erstellt ein neues Hacker-Dossier"""
        hour   = int((now % 86400) / 3600)
        skill  = self._calc_skill([attack_type], tools, 1)
        
        dossier = HackerDossier(
            hacker_id         = hacker_id,
            profile_type      = HackerProfile.UNKNOWN,
            fingerprints      = [fp],
            known_ips         = {ip},
            attack_timeline   = [{
                "time": now, "type": attack_type,
                "ip": ip, "tools": list(tools)
            }],
            skill_level       = skill,
            threat_score      = 0.0,
            active_hours      = [hour],
            preferred_attacks = [attack_type],
            tools_used        = tools,
            first_detected    = now,
            last_activity     = now,
            total_attempts    = 1,
            status            = TrackingStatus.ACTIVE,
            group_id          = None,
        )

        dossier.threat_score = self._calc_threat_score(dossier)
        dossier.profile_type = self._determine_profile(dossier)

        self.dossiers[hacker_id] = dossier
        return dossier

    def _update_dossier(
        self,
        hacker_id:   str,
        ip:          str,
        fp:          AttackFingerprint,
        attack_type: str,
        tools:       Set[str],
        now:         float,
    ) -> HackerDossier:
        """Aktualisiert ein bestehendes Dossier"""
        d    = self.dossiers[hacker_id]
        hour = int((now % 86400) / 3600)

        d.fingerprints.append(fp)
        if len(d.fingerprints) > 100:
            d.fingerprints = d.fingerprints[-100:]

        d.known_ips.add(ip)
        d.attack_timeline.append({
            "time": now, "type": attack_type,
            "ip": ip, "tools": list(tools)
        })
        if len(d.attack_timeline) > 1000:
            d.attack_timeline = d.attack_timeline[-1000:]

        d.tools_used.update(tools)
        d.last_activity = now
        d.total_attempts += 1
        d.status = TrackingStatus.ACTIVE

        if hour not in d.active_hours:
            d.active_hours.append(hour)
        if attack_type not in d.preferred_attacks:
            d.preferred_attacks.append(attack_type)

        all_types    = [e["type"] for e in d.attack_timeline]
        d.skill_level  = self._calc_skill(all_types, d.tools_used, d.total_attempts)
        d.threat_score = self._calc_threat_score(d)
        d.profile_type = self._determine_profile(d)

        return d

    # ══════════════════════════════════════════════
    # BEWERTUNGS-ALGORITHMEN
    # ══════════════════════════════════════════════

    def _calc_skill(
        self,
        attack_types: List[str],
        tools:        Set[str],
        attempts:     int,
    ) -> float:
        """Berechnet das Skill-Level (0-10)"""
        skill = 1.0

        # Vielfalt der Angriffe
        unique = len(set(attack_types))
        skill += min(unique * 0.4, 3.0)

        # Fortgeschrittene Tools
        advanced = {"metasploit", "mimikatz", "custom_tool", "burp_suite"}
        if tools & advanced:
            skill += 2.5
        elif tools:
            skill += 1.0

        # Hartnäckigkeit
        if attempts > 500:
            skill += 2.0
        elif attempts > 100:
            skill += 1.5
        elif attempts > 50:
            skill += 1.0
        elif attempts > 10:
            skill += 0.5

        # Komplexe Angriffstypen
        complex_attacks = {
            "zero_day", "privilege_escalation",
            "man_in_the_middle", "data_exfiltration"
        }
        if any(a in complex_attacks for a in attack_types):
            skill += 1.5

        return min(round(skill, 1), 10.0)

    def _calc_threat_score(self, d: HackerDossier) -> float:
        """Berechnet den Bedrohungsscore (0-100)"""
        score = 0.0

        score += d.skill_level * 5.0            # Max 50
        score += min(len(d.known_ips) * 3, 15)  # Max 15
        score += min(len(d.preferred_attacks) * 2, 10)  # Max 10

        # Aktualität
        since = time.time() - d.last_activity
        if since < 300:      # < 5 Min
            score += 15
        elif since < 3600:   # < 1 Stunde
            score += 8
        elif since < 86400:  # < 1 Tag
            score += 3

        # Gruppen-Bonus
        if d.group_id:
            score += 10

        return min(round(score, 1), 100.0)

    def _determine_profile(self, d: HackerDossier) -> HackerProfile:
        """Bestimmt das Hacker-Profil"""
        s = d.skill_level

        if s < 2.0:
            return HackerProfile.SCRIPT_KIDDIE
        elif s < 4.0:
            return HackerProfile.OPPORTUNIST
        elif s < 6.0:
            return HackerProfile.PROFESSIONAL
        elif s < 7.5:
            return HackerProfile.APT_GROUP
        elif s < 9.0:
            return HackerProfile.STATE_ACTOR
        else:
            return HackerProfile.STATE_ACTOR

    # ══════════════════════════════════════════════
    # GRUPPEN-KORRELATION
    # ══════════════════════════════════════════════

    def _correlate_groups(
        self, hacker_id: str, attack_type: str, ip: str
    ):
        """Erkennt koordinierte Gruppenangriffe"""
        self.attack_groups[attack_type].add(hacker_id)

        group = self.attack_groups[attack_type]
        if len(group) >= 3:
            group_id = f"GROUP-{attack_type[:8].upper()}"

            if group_id not in self.known_groups:
                self.known_groups[group_id] = {
                    "id":          group_id,
                    "attack_type": attack_type,
                    "members":     set(),
                    "first_seen":  time.time(),
                }
                self.stats["groups_detected"] += 1

            self.known_groups[group_id]["members"].add(hacker_id)

            # Gruppe im Dossier vermerken
            if hacker_id in self.dossiers:
                d = self.dossiers[hacker_id]
                if not d.group_id:
                    d.group_id     = group_id
                    d.skill_level  = min(d.skill_level + 0.5, 10.0)
                    d.threat_score = self._calc_threat_score(d)
                    if d.profile_type == HackerProfile.PROFESSIONAL:
                        d.profile_type = HackerProfile.APT_GROUP

    # ══════════════════════════════════════════════
    # PUBLIC API
    # ══════════════════════════════════════════════

    def get_dossier(self, hacker_id: str) -> Optional[Dict]:
        """Gibt ein Dossier als lesbares Dictionary zurück"""
        if hacker_id not in self.dossiers:
            return None
        d = self.dossiers[hacker_id]
        return {
            "🆔 Hacker-ID":         d.hacker_id,
            "👤 Profil":            d.profile_type.value,
            "⚡ Skill-Level":       f"{d.skill_level:.1f} / 10",
            "🎯 Threat-Score":      f"{d.threat_score:.1f} / 100",
            "🚦 Status":            d.status.value,
            "🌐 Bekannte IPs":      list(d.known_ips),
            "🔧 Tools":             list(d.tools_used),
            "⚔️  Bevorzugte Angriffe": d.preferred_attacks[:5],
            "🕐 Aktive Stunden":    sorted(d.active_hours),
            "📊 Gesamt-Angriffe":   d.total_attempts,
            "👥 Gruppe":            d.group_id or "Keine",
            "📅 Erste Erkennung":   time.ctime(d.first_detected),
            "📅 Letzte Aktivität":  time.ctime(d.last_activity),
            "🔬 Fingerabdrücke":    len(d.fingerprints),
        }

    def get_all_threats(self) -> List[Dict]:
        """Gibt alle Bedrohungen sortiert nach Threat-Score zurück"""
        threats = []
        for hid, d in self.dossiers.items():
            threats.append({
                "id":           hid,
                "profile":      d.profile_type.value,
                "skill":        d.skill_level,
                "threat_score": d.threat_score,
                "status":       d.status.value,
                "ips":          len(d.known_ips),
                "attacks":      d.total_attempts,
                "group":        d.group_id,
            })
        return sorted(
            threats,
            key=lambda x: x["threat_score"],
            reverse=True
        )

    def get_tracker_status(self) -> Dict:
        """Gibt den aktuellen Tracker-Status zurück"""
        return {
            "🕵️  System":         f"{self.SYSTEM_NAME} Hacker Tracker",
            "⚡ Powered by":      self.POWERED_BY,
            "📊 Verfolgte Hacker":len(self.dossiers),
            "🔴 Aktiv":           sum(
                                      1 for d in self.dossiers.values()
                                      if d.status == TrackingStatus.ACTIVE
                                  ),
            "👥 Gruppen erkannt": len(self.known_groups),
            "📝 Attack-Log":      len(self.attack_log),
            "🎯 Höchster Score":  self.stats["highest_threat"],
            "🔧 Tool-Signaturen": len(self.tool_signatures),
            "📡 Status":          "🟢 AKTIV",
        }