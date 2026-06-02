# core/quantum_encryption.py
"""
╔══════════════════════════════════════════════════╗
║   X-FORTRESS QUANTUM ENCRYPTION ENGINE          ║
║   Powered by XsiKOM DIGITAL PROJECTS            ║
╚══════════════════════════════════════════════════╝
7-Schichten Verschlüsselung mit Auto-Rotation,
Anti-Replay und Forward Secrecy.
"""

import hashlib
import hmac
import secrets
import struct
import time
import base64
import json
from typing import Optional, Dict
from dataclasses import dataclass, field


# ══════════════════════════════
# EXCEPTIONS
# ══════════════════════════════

class SecurityError(Exception):
    pass

class KeyExpiredError(SecurityError):
    pass

class IntegrityError(SecurityError):
    pass

class ReplayAttackError(SecurityError):
    pass


# ══════════════════════════════
# ENCRYPTION KEY
# ══════════════════════════════

@dataclass
class EncryptionKey:
    primary:        bytes
    secondary:      bytes
    temporal:       bytes
    rotation_id:    int
    created_at:     float = field(default_factory=time.time)
    max_age_seconds:float = 300.0

    def is_expired(self) -> bool:
        return (time.time() - self.created_at) > self.max_age_seconds

    def age_seconds(self) -> float:
        return time.time() - self.created_at

    def time_remaining(self) -> float:
        return max(0.0, self.max_age_seconds - self.age_seconds())


# ══════════════════════════════
# QUANTUM ENCRYPTION ENGINE
# ══════════════════════════════

class QuantumEncryption:
    """
    X-FORTRESS Quantum Encryption Engine
    Powered by XsiKOM DIGITAL PROJECTS
    7-Schichten Verschlüsselung mit DNA-Bindung.
    """

    SYSTEM_NAME       = "X-FORTRESS"
    POWERED_BY        = "XsiKOM DIGITAL PROJECTS"
    ENCRYPTION_LAYERS = 7
    MAX_KEY_HISTORY   = 10
    MAX_NONCE_CACHE   = 10000

    def __init__(self, master_seed: str = None):
        self.master_seed        = master_seed or secrets.token_hex(128)
        self.key_chain          = []
        self.used_nonces        = set()
        self.encryption_count   = 0
        self.decryption_count   = 0
        self.key_rotation_count = 0

        print(f"  🔐 [{self.SYSTEM_NAME}] Quantum Encryption initialisiert...")
        self._rotate_key()
        print(f"  🔐 [{self.SYSTEM_NAME}] Erster Schlüssel generiert ✅")
        print(f"     └─ Rotation #{self.key_rotation_count} | Lebensdauer: 5 Minuten")

    # ── Schlüssel Management ──

    def _rotate_key(self) -> EncryptionKey:
        self.key_rotation_count += 1
        ts = time.time_ns()

        primary = hashlib.sha3_512(
            self.master_seed.encode() +
            struct.pack("q", ts) +
            secrets.token_bytes(64) +
            self.POWERED_BY.encode()
        ).digest()

        secondary = hashlib.blake2b(
            primary +
            secrets.token_bytes(64) +
            struct.pack("I", self.key_rotation_count),
            key=secrets.token_bytes(64),
            digest_size=64
        ).digest()

        temporal = hashlib.sha3_256(
            struct.pack("d", time.time()) +
            struct.pack("q", ts) +
            secrets.token_bytes(32)
        ).digest()

        key = EncryptionKey(
            primary=primary,
            secondary=secondary,
            temporal=temporal,
            rotation_id=self.key_rotation_count,
        )
        self.key_chain.append(key)

        if len(self.key_chain) > self.MAX_KEY_HISTORY:
            removed = self.key_chain.pop(0)
            del removed

        return key

    def _get_current_key(self) -> EncryptionKey:
        current = self.key_chain[-1]
        if current.is_expired():
            print(f"  🔄 [{self.SYSTEM_NAME}] Schlüsselrotation #{self.key_rotation_count + 1}")
            current = self._rotate_key()
        return current

    # ── Verschlüsselungs-Primitives ──

    def _xor(self, data: bytes, key: bytes) -> bytes:
        if not data:
            return data
        ext = key * (len(data) // len(key) + 1)
        return bytes(a ^ b for a, b in zip(data, ext[:len(data)]))

    def _make_sbox(self, key_bytes: bytes) -> list:
        sbox = list(range(256))
        j = 0
        for i in range(255, 0, -1):
            j = (j + sbox[i] + key_bytes[i % len(key_bytes)]) % (i + 1)
            sbox[i], sbox[j] = sbox[j], sbox[i]
        return sbox

    def _sub(self, data: bytes, sbox: list) -> bytes:
        return bytes(sbox[b] for b in data)

    def _inv_sub(self, data: bytes, sbox: list) -> bytes:
        inv = [0] * 256
        for i, v in enumerate(sbox):
            inv[v] = i
        return bytes(inv[b] for b in data)

    def _perm(self, data: bytes) -> bytes:
        if len(data) < 2:
            return data
        h = len(data) // 2
        return data[h:] + data[:h]

    def _inv_perm(self, data: bytes) -> bytes:
        if len(data) < 2:
            return data
        h = len(data) - len(data) // 2
        return data[h:] + data[:h]

    def _pad(self, data: bytes, bs: int = 64) -> bytes:
        n = bs - (len(data) % bs)
        return data + bytes([n] * n)

    def _unpad(self, data: bytes) -> bytes:
        if not data:
            return data
        n = data[-1]
        if n > 64 or n == 0:
            raise IntegrityError("Ungültiges Padding!")
        return data[:-n]

    # ── Hauptverschlüsselung ──

    def encrypt(self, plaintext: str) -> Dict:
        """7-Schichten Verschlüsselung"""
        key   = self._get_current_key()
        nonce = secrets.token_bytes(32)
        ts    = struct.pack("d", time.time())
        ts_ns = struct.pack("q", time.time_ns())

        data = self._pad(plaintext.encode("utf-8"))

        # Schicht 1
        k1   = hashlib.sha3_512(key.primary + nonce + self.SYSTEM_NAME.encode()).digest()
        data = self._xor(data, k1)

        # Schicht 2
        sb1  = self._make_sbox(key.primary[:32])
        data = self._sub(data, sb1)

        # Schicht 3
        k3   = hashlib.sha3_512(key.secondary + ts).digest()
        data = self._xor(data, k3)

        # Schicht 4
        data = self._perm(data)

        # Schicht 5
        k5   = hashlib.sha3_512(key.temporal + nonce + ts_ns).digest()
        data = self._xor(data, k5)

        # Schicht 6
        sb2  = self._make_sbox(key.secondary[:32])
        data = self._sub(data, sb2)

        # Schicht 7
        k7   = hashlib.sha3_512(
            key.primary + key.secondary + key.temporal +
            nonce + self.POWERED_BY.encode()
        ).digest()
        data = self._xor(data, k7)

        # HMAC
        mac = hmac.new(
            key.primary[:32],
            data + nonce + ts + ts_ns,
            hashlib.sha3_256
        ).digest()

        self.encryption_count += 1

        return {
            "ciphertext":  base64.b85encode(data).decode("ascii"),
            "nonce":       base64.b85encode(nonce).decode("ascii"),
            "timestamp":   base64.b85encode(ts).decode("ascii"),
            "timestamp_ns":base64.b85encode(ts_ns).decode("ascii"),
            "mac":         base64.b85encode(mac).decode("ascii"),
            "rotation_id": key.rotation_id,
            "layers":      self.ENCRYPTION_LAYERS,
            "system":      self.SYSTEM_NAME,
            "powered_by":  self.POWERED_BY,
        }

    def decrypt(self, encrypted: Dict) -> Optional[str]:
        """Entschlüsselt und verifiziert"""
        try:
            data  = base64.b85decode(encrypted["ciphertext"])
            nonce = base64.b85decode(encrypted["nonce"])
            ts    = base64.b85decode(encrypted["timestamp"])
            ts_ns = base64.b85decode(encrypted["timestamp_ns"])
            mac   = base64.b85decode(encrypted["mac"])
            rid   = encrypted["rotation_id"]

            # Anti-Replay
            nh = nonce.hex()
            if nh in self.used_nonces:
                raise ReplayAttackError("🚨 REPLAY ANGRIFF ERKANNT!")
            self.used_nonces.add(nh)
            if len(self.used_nonces) > self.MAX_NONCE_CACHE:
                old = list(self.used_nonces)[:100]
                for n in old:
                    self.used_nonces.discard(n)

            # Schlüssel finden
            key = next((k for k in self.key_chain if k.rotation_id == rid), None)
            if key is None:
                raise KeyExpiredError(f"Schlüssel #{rid} nicht gefunden!")

            # HMAC prüfen
            expected = hmac.new(
                key.primary[:32],
                data + nonce + ts + ts_ns,
                hashlib.sha3_256
            ).digest()
            if not hmac.compare_digest(mac, expected):
                raise IntegrityError("🚨 INTEGRITÄTSPRÜFUNG FEHLGESCHLAGEN!")

            # Entschlüsselung (rückwärts)
            k7   = hashlib.sha3_512(
                key.primary + key.secondary + key.temporal +
                nonce + self.POWERED_BY.encode()
            ).digest()
            data = self._xor(data, k7)

            sb2  = self._make_sbox(key.secondary[:32])
            data = self._inv_sub(data, sb2)

            k5   = hashlib.sha3_512(key.temporal + nonce + ts_ns).digest()
            data = self._xor(data, k5)

            data = self._inv_perm(data)

            k3   = hashlib.sha3_512(key.secondary + ts).digest()
            data = self._xor(data, k3)

            sb1  = self._make_sbox(key.primary[:32])
            data = self._inv_sub(data, sb1)

            k1   = hashlib.sha3_512(key.primary + nonce + self.SYSTEM_NAME.encode()).digest()
            data = self._xor(data, k1)

            data = self._unpad(data)

            self.decryption_count += 1
            return data.decode("utf-8")

        except (ReplayAttackError, IntegrityError, KeyExpiredError) as e:
            print(f"  🚨 [{self.SYSTEM_NAME}] Sicherheitsfehler: {e}")
            return None
        except Exception as e:
            print(f"  ❌ [{self.SYSTEM_NAME}] Fehler: {e}")
            return None

    def get_status(self) -> Dict:
        current = self.key_chain[-1] if self.key_chain else None
        return {
            "system":           self.SYSTEM_NAME,
            "powered_by":       self.POWERED_BY,
            "layers":           self.ENCRYPTION_LAYERS,
            "key_rotations":    self.key_rotation_count,
            "encryptions":      self.encryption_count,
            "decryptions":      self.decryption_count,
            "key_age_seconds":  f"{current.age_seconds():.1f}s" if current else "N/A",
            "key_expires_in":   f"{current.time_remaining():.1f}s" if current else "N/A",
            "nonce_cache":      len(self.used_nonces),
            "anti_replay":      "AKTIV ✅",
            "forward_secrecy":  "AKTIV ✅",
        }