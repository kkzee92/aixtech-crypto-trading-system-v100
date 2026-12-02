# System Architecture (v100)

Paper-only information system:
1. Synthetic or sanitized data generation (data.py)
2. Multi-factor strategy computation per asset class (strategies.py)
3. Anomaly veto + adaptive sizing
4. Audit logging with hash chain + Merkle + HMAC (security.py)
5. CLI demo interface (cli.py)

All components designed for safe AI-agent interaction and CI.
