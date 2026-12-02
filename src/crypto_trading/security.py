"""Enhanced zero-trust security helpers for paper-only system (v100)."""
import hashlib
import hmac
import json
import re
from typing import Dict, Any, List
from cryptography.fernet import Fernet
import os
import time
from datetime import datetime
import numpy as np

class AuditLog:
    def __init__(self):
        self.chain = []
        self.prev_hash = "0" * 64

    def log(self, event: Dict[str, Any]) -> str:
        event = {**event, "ts": datetime.utcnow().isoformat() + "Z"}
        payload = json.dumps(event, sort_keys=True, default=str)
        digest = hashlib.sha256((self.prev_hash + payload).encode()).hexdigest()
        self.chain.append({"event": event, "hash": digest, "prev": self.prev_hash})
        self.prev_hash = digest
        return digest

    def merkle_root(self) -> str:
        if not self.chain:
            return ""
        hashes = [h["hash"] for h in self.chain]
        while len(hashes) > 1:
            if len(hashes) % 2:
                hashes.append(hashes[-1])
            hashes = [hashlib.sha256((hashes[i] + hashes[i+1]).encode()).hexdigest() for i in range(0, len(hashes), 2)]
        return hashes[0]

    def verify_chain(self) -> bool:
        prev = "0" * 64
        for item in self.chain:
            payload = json.dumps(item["event"], sort_keys=True, default=str)
            expected = hashlib.sha256((prev + payload).encode()).hexdigest()
            if expected != item["hash"]:
                return False
            prev = item["hash"]
        return True

def redact_secrets(text: str) -> str:
    patterns = [
        r"sk-[a-zA-Z0-9_-]{20,}",
        r"sk-ant-[a-zA-Z0-9_-]{20,}",
        r"xai-[a-zA-Z0-9_-]{20,}",
        r"sk-or-v1-[a-zA-Z0-9_-]{20,}",
        r"[A-Za-z0-9]{32,}",  # broad token-like
        r"0x[a-fA-F0-9]{40}",
        r"-----BEGIN[A-Z ]+PRIVATE KEY-----",
    ]
    for p in patterns:
        text = re.sub(p, "[REDACTED]", text)
    return text

def detect_anomaly(values: np.ndarray, threshold: float = 3.0) -> bool:
    if len(values) < 10:
        return False
    # v100: higher moments + improved multi-stat
    z = np.abs((values[-1] - np.mean(values)) / (np.std(values) + 1e-8))
    mad = np.median(np.abs(values - np.median(values)))
    mad_z = np.abs(values[-1] - np.median(values)) / (mad * 1.4826 + 1e-8)
    # simple higher moment proxy (kurtosis-like)
    kurt = np.mean(((values - np.mean(values)) / (np.std(values) + 1e-8)) ** 4) - 3
    return z > threshold or mad_z > threshold or abs(kurt) > 5

class RateLimiter:
    def __init__(self, max_calls: int = 20, window_sec: int = 60):
        self.max_calls = max_calls
        self.window_sec = window_sec
        self.calls = []

    def allow(self) -> bool:
        now = time.time()
        self.calls = [t for t in self.calls if now - t < self.window_sec]
        if len(self.calls) >= self.max_calls:
            return False
        self.calls.append(now)
        return True
