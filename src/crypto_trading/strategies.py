"""Enhanced multi-factor adaptive strategies per asset class with refined indicators and regimes (v100)."""
import pandas as pd
import numpy as np
from typing import List, Dict

def _rsi(series: pd.Series, period: int = 14) -> pd.Series:
    delta = series.diff()
    gain = delta.where(delta > 0, 0).rolling(period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(period).mean()
    rs = gain / (loss + 1e-10)
    return 100 - (100 / (1 + rs))

def _atr(df: pd.DataFrame, period: int = 14) -> pd.Series:
    high_low = df["high"] - df["low"]
    high_close = np.abs(df["high"] - df["close"].shift())
    low_close = np.abs(df["low"] - df["close"].shift())
    tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    return tr.rolling(period).mean()

def _dmi_proxy(df: pd.DataFrame, period: int = 14) -> pd.Series:
    # Simplified ADX/DMI proxy
    up = df["high"].diff()
    down = -df["low"].diff()
    plus_dm = np.where((up > down) & (up > 0), up, 0)
    minus_dm = np.where((down > up) & (down > 0), down, 0)
    tr = _atr(df, 1)
    plus_di = 100 * pd.Series(plus_dm).rolling(period).mean() / (tr.rolling(period).mean() + 1e-10)
    minus_di = 100 * pd.Series(minus_dm).rolling(period).mean() / (tr.rolling(period).mean() + 1e-10)
    dx = 100 * np.abs(plus_di - minus_di) / (plus_di + minus_di + 1e-10)
    return dx.rolling(period).mean()

def generate_signals(df: pd.DataFrame, asset_class: str = "major") -> List[Dict]:
    if len(df) < 50:
        return []
    df = df.copy()
    df["ema_short"] = df["close"].ewm(span=12).mean()
    df["ema_long"] = df["close"].ewm(span=26).mean()
    df["rsi"] = _rsi(df["close"])
    df["atr"] = _atr(df)
    df["dmi"] = _dmi_proxy(df)
    # volume profile proxy already in data
    signals = []
    for i in range(50, len(df)):
        row = df.iloc[i]
        bias = 0
        score = 0.0
        # Trend + DMI
        if row["ema_short"] > row["ema_long"] and row["dmi"] > 20:
            bias += 1
            score += 0.3
        elif row["ema_short"] < row["ema_long"] and row["dmi"] > 20:
            bias -= 1
            score += 0.3
        # Mean reversion
        if row["rsi"] < 30:
            bias += 1
            score += 0.2
        elif row["rsi"] > 70:
            bias -= 1
            score += 0.2
        # Liquidity / volume
        if row.get("liquidity_proxy", 0) > df["liquidity_proxy"].mean():
            score += 0.1
        size_factor = max(0.1, min(1.0, score * (1 if asset_class != "high_vol" else 0.3)))
        if asset_class == "stable":
            bias = 0 if abs(row["close"] - 1.0) < 0.005 else bias
        signals.append({
            "timestamp": str(row["timestamp"]),
            "bias": int(np.sign(bias)),
            "score": round(float(score), 3),
            "size_factor": round(float(size_factor), 3),
            "asset_class": asset_class,
            "indicators": {"rsi": round(float(row["rsi"]), 2), "dmi": round(float(row["dmi"]), 2)}
        })
    return signals
