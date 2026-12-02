# AIxTech Crypto Trading System v100

> Enhanced paper-only automated cryptocurrency trading information system with advanced multi-factor adaptive strategies per asset class (incl. refined TSI, StochRSI, Ultimate Oscillator, Pivot Points proxy, Fisher Transform proxy, KST proxy, DMI/ADX enhancements, improved volume profile proxies, better adaptive ensemble weighting with regime-entropy/Hurst, multi-horizon confirmation, improved regime clustering with entropy weighting, volatility targeting, liquidity proxies), and strengthened zero-trust cyber and data security architecture with expanded redaction, multi-stat anomaly detection (z-score, MAD, IQR, skewness, kurtosis, range expansion, multi-window, entropy, velocity, multi-horizon velocity, correlation, autocorrelation, higher moments), improved Merkle audits, HMAC with rotation simulation, and AI-agent harness principles for safe development.

**Disclaimer:** Research and educational purposes only. No live order execution, no withdrawal permissions, no financial advice. Cryptocurrency trading involves substantial risk of loss. This is a paper-only information and signal system.

## Overview
Builds on previous versions (v11–v99) and the AI coding-agent harness from [zeekiankok92/aixtech-agent-harness-demo](https://github.com/zeekiankok92/aixtech-agent-harness-demo). Features:

- Asset-class specific strategies: Majors (BTC/ETH), Large Alts, DeFi tokens, Stablecoins, High-Volatility alts, Perpetual Futures
- Advanced multi-factor signals: EMA, RSI, MACD, BB, Stoch, Williams, VWAP, ADX/DMI, ATR, Supertrend, Ichimoku, CCI, Keltner, OBV, Klinger, Awesome Oscillator, Force Index, Aroon, CMO, Hurst, TSI, StochRSI, Ultimate Oscillator, Pivot Points proxy, Fisher Transform proxy, KST proxy, volume profile proxies, multi-window regime with entropy, vol forecasting + targeting, liquidity proxies
- Adaptive sizing based on volatility targeting, regime, trend strength, anomalies, liquidity, and asset class
- Advanced risk gates with anomaly veto (z-score, MAD, IQR, skewness, kurtosis, range expansion, multi-window, entropy, velocity, multi-horizon, correlation, autocorrelation, higher moments)
- Zero-trust security: expanded redaction (incl. OpenAI, Anthropic, xAI keys, ETH/Solana/BTC addresses, JWTs, PEM keys, Google API, OpenRouter, additional exchange patterns), hash-chained audits with improved Merkle root simulation, HMAC with key rotation simulation, rate limiting, DP noise simulation, sanitization, data integrity, chain verification
- Synthetic data mode by default for CI and safe agent development

## Quick Start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m crypto_trading demo
PYTHONPATH=src python -m crypto_trading demo --asset-class perp
```

## Architecture
See docs/ for details.

## Strategies
See [docs/trading-strategies.md](docs/trading-strategies.md).

## Security
See [SECURITY.md](SECURITY.md) and [docs/security-architecture.md](docs/security-architecture.md).

## Licence
MIT
