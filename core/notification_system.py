# core/notification_system.py
# X-FORTRESS NOTIFICATION SYSTEM
# Powered by XsiKOM DIGITAL PROJECTS

import time
import smtplib
import threading
import json
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dataclasses import dataclass, field
from typing import List, Dict, Optional
from collections import deque
from enum import Enum


class AlertLevel(Enum):
    INFO     = "INFO"
    WARNING  = "WARNING"
    HIGH     = "HIGH"
    CRITICAL = "CRITICAL"
    BREACH   = "FORTRESS_BREACH"


@dataclass
class Alert:
    level:       AlertLevel
    title:       str
    message:     str
    source_ip:   str
    attack_type: str
    timestamp:   float = field(default_factory=time.time)
    sent:        bool  = False
    alert_id:    str   = ""

    def __post_init__(self):
        if not self.alert_id:
            self.alert_id = "ALERT-" + str(int(self.timestamp * 1000))[-8:]


class NotificationSystem:
    """
    X-FORTRESS Notification System
    E-Mail Alarme bei Angriffen
    Powered by XsiKOM DIGITAL PROJECTS
    """

    SYSTEM_NAME = "X-FORTRESS"
    POWERED_BY  = "XsiKOM DIGITAL PROJECTS"

    def __init__(self, config: Dict = None):
        cfg = config or {}
        email_cfg = cfg.get("email_notifications", {})

        self.enabled      = email_cfg.get("enabled", False)
        self.smtp_server  = email_cfg.get("smtp_server", "smtp.gmail.com")
        self.smtp_port    = email_cfg.get("smtp_port", 587)
        self.sender       = email_cfg.get("sender_email", "")
        self.receiver     = email_cfg.get("receiver_email", "")
        self.password     = email_cfg.get("password", "")
        self.notify_on    = email_cfg.get(
            "notify_on", ["CRITICAL", "FORTRESS_BREACH"]
        )

        self.alert_queue: deque     = deque(maxlen=1000)
        self.sent_count:  int       = 0
        self.fail_count:  int       = 0
        self.all_alerts:  List[Alert] = []

        self.cooldown:    Dict[str, float] = {}
        self.cooldown_sec = 300

        print("[X-FORTRESS] Notification System initialisiert!")
        status = "AKTIV" if self.enabled else "DEAKTIVIERT (konfiguriere .env)"
        print("     E-Mail: " + status)
        print("     Alarm-Level: " + str(self.notify_on))

    def send_alert(
        self,
        threat_level: str,
        source_ip:    str,
        attack_type:  str,
        details:      str = "",
    ) -> bool:
        """Sendet einen Sicherheitsalarm"""
        alert = Alert(
            level       = AlertLevel(threat_level)
                          if threat_level in [l.value for l in AlertLevel]
                          else AlertLevel.WARNING,
            title       = "X-FORTRESS ALARM: " + threat_level,
            message     = details,
            source_ip   = source_ip,
            attack_type = attack_type,
        )

        self.alert_queue.append(alert)
        self.all_alerts.append(alert)

        if threat_level not in self.notify_on:
            return False

        # Cooldown pruefen
        cd_key = source_ip + "_" + attack_type
        last   = self.cooldown.get(cd_key, 0)
        if time.time() - last < self.cooldown_sec:
            return False
        self.cooldown[cd_key] = time.time()

        if self.enabled and self.sender and self.receiver:
            thread = threading.Thread(
                target=self._send_email,
                args=(alert,),
                daemon=True,
            )
            thread.start()
            return True
        else:
            self._log_alert(alert)
            return False

    def _build_email_body(self, alert: Alert) -> str:
        return (
            "X-FORTRESS SECURITY ALERT\n"
            "==========================\n\n"
            "System:      " + self.SYSTEM_NAME + "\n"
            "Powered by:  " + self.POWERED_BY  + "\n"
            "Time:        " + time.ctime(alert.timestamp) + "\n"
            "Alert ID:    " + alert.alert_id    + "\n\n"
            "THREAT DETAILS\n"
            "--------------\n"
            "Level:       " + alert.level.value + "\n"
            "Source IP:   " + alert.source_ip   + "\n"
            "Attack Type: " + alert.attack_type + "\n"
            "Details:     " + alert.message     + "\n\n"
            "ACTION\n"
            "------\n"
            "Der Angriff wurde erkannt und in das Decoy-System\n"
            "umgeleitet. Der Angreifer wurde vollstaendig verfolgt.\n"
            "Alle Aktivitaeten wurden No-Trace protokolliert.\n\n"
            "X-FORTRESS | " + self.POWERED_BY + "\n"
        )

    def _send_email(self, alert: Alert):
        """Sendet E-Mail (laeuft in separatem Thread)"""
        try:
            msg            = MIMEMultipart()
            msg["From"]    = self.sender
            msg["To"]      = self.receiver
            msg["Subject"] = "X-FORTRESS ALARM: " + alert.level.value + " von " + alert.source_ip

            body = self._build_email_body(alert)
            msg.attach(MIMEText(body, "plain"))

            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.sender, self.password)
            server.send_message(msg)
            server.quit()

            alert.sent  = True
            self.sent_count += 1
            print("[X-FORTRESS] E-Mail Alarm gesendet: " + alert.alert_id)

        except Exception as e:
            self.fail_count += 1
            print("[X-FORTRESS] E-Mail Fehler: " + str(e))

    def _log_alert(self, alert: Alert):
        """Loggt Alarm wenn E-Mail deaktiviert"""
        print(
            "[X-FORTRESS] ALARM [" + alert.level.value + "] "
            + alert.source_ip + " | " + alert.attack_type
        )

    def get_recent_alerts(self, n: int = 10) -> List[Dict]:
        """Gibt die letzten N Alarme zurueck"""
        recent = list(self.alert_queue)[-n:]
        return [
            {
                "id":      a.alert_id,
                "level":   a.level.value,
                "ip":      a.source_ip,
                "type":    a.attack_type,
                "time":    time.ctime(a.timestamp),
                "sent":    a.sent,
            }
            for a in recent
        ]

    def get_stats(self) -> Dict:
        by_level = {}
        for a in self.all_alerts:
            lv = a.level.value
            by_level[lv] = by_level.get(lv, 0) + 1

        return {
            "total":    len(self.all_alerts),
            "sent":     self.sent_count,
            "failed":   self.fail_count,
            "by_level": by_level,
        }

    def test_connection(self) -> bool:
        """Testet die E-Mail Verbindung"""
        if not self.enabled:
            return False
        try:
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.sender, self.password)
            server.quit()
            return True
        except Exception:
            return False

    def get_status(self) -> Dict:
        stats = self.get_stats()
        return {
            "System":        self.SYSTEM_NAME,
            "Powered by":    self.POWERED_BY,
            "E-Mail":        "AKTIV" if self.enabled else "DEAKTIVIERT",
            "SMTP":          self.smtp_server + ":" + str(self.smtp_port),
            "Alarm-Level":   self.notify_on,
            "Gesamt Alarme": stats["total"],
            "Gesendet":      stats["sent"],
            "Fehler":        stats["failed"],
            "Nach Level":    stats["by_level"],
            "Status":        "AKTIV",
        }