# Secure Crypto Trading System v2

**Automated cryptocurrency trading information system** with multi-agent architecture, robust cyber/data security, deterministic risk gates, and asset-class-specific strategy frameworks.

> **Educational / Research / Paper-Trading Framework Only**  
> This repository provides architectural patterns, strategy templates, and security controls. It is **not** a production trading bot. Never use real API keys with withdrawal permissions. Prefer paper trading, testnets, or fully isolated environments.

## Key Principles

- **Security-first**: API keys never leave controlled environments; no withdrawal scope; TEE-inspired key custody patterns; immutable audit logs.
- **Risk gates before execution**: Synchronous pre-trade checks (position size, drawdown, exposure, volatility, correlation).
- **Asset-class specialization**: Distinct strategy modules for BTC, ETH, major alts, mid/small-cap alts, stablecoins, and DeFi.
- **Multi-agent orchestration**: Specialist agents for research/analysis; pure code for risk enforcement and execution.
- **Observability & recovery**: Structured logging, circuit breakers, kill switches, state reconciliation.

## Architecture Overview

```
Data Ingestion (WebSocket + REST fallback)
        ↓
Multi-Agent Analysis Layer (specialists)
        ↓
Decision / Proposal Agent
        ↓
Deterministic Risk Gate (hard-coded rules)
        ↓
Paper / Simulated Execution Engine
        ↓
Audit Log + State Store + Monitoring
```

See `docs/architecture.md` and `docs/security-architecture.md` for details.

## Asset-Class Strategies

Strategies are modular and can be swapped independently. See `docs/strategies-per-asset-class.md` and `src/strategies/`.

| Asset Class          | Primary Style                  | Risk Profile |
|----------------------|--------------------------------|--------------|
| BTC                  | Trend + mean-reversion hybrid  | Lower        |
| ETH                  | Trend + funding rate awareness | Medium       |
| Major Alts (top 20)  | Momentum + relative strength   | Medium       |
| Mid/Small Caps       | High-volatility breakout       | Higher       |
| Stablecoins          | Arbitrage / yield monitoring   | Lowest       |
| DeFi tokens          | On-chain signals + narrative   | Higher       |

## Quick Start (Paper Mode)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Configure environment (never commit secrets)
cp config/example.env .env

# Run paper trading simulation
python -m src.main --mode paper --strategy btc_trend
```

## Security Checklist

- [ ] API keys stored only in environment variables or secrets manager
- [ ] Keys scoped to trade-only (no withdrawals)
- [ ] IP allowlisting enabled where possible
- [ ] Rate-limit handling and exponential backoff
- [ ] Pre-trade risk gates active
- [ ] Kill switch tested
- [ ] Audit log integrity checks
- [ ] Regular key rotation policy

## Disclaimer

Cryptocurrency trading involves substantial risk of loss. This software is provided for educational and research purposes only. The authors and contributors accept no liability for any trading losses or damages arising from its use.

## License

MIT License — see [LICENSE](LICENSE).
