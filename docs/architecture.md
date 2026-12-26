# System Architecture

## Layers

### 1. Data Ingestion Layer
- Real-time market data via WebSockets (multiple exchanges)
- REST fallback for reliability
- Normalization to a common internal schema (OHLCV, order book snapshots, funding rates, open interest)
- Rate-limit aware with exponential backoff and circuit breakers

### 2. Multi-Agent Analysis Layer
Specialist agents (LLM-capable or pure algorithmic) that consume a shared market snapshot:
- Market microstructure agent
- Technical analysis agent
- On-chain / DeFi agent
- Sentiment / narrative agent (optional)
- Risk context agent

Agents propose insights only. They never place orders.

### 3. Decision / Proposal Layer
Aggregates agent outputs into a structured trade proposal (or "no trade") with confidence and rationale.

### 4. Deterministic Risk Gate (Non-negotiable)
Pure code, no LLM involvement:
- Maximum position size (% of equity)
- Maximum portfolio heat / exposure
- Drawdown limits (daily / weekly)
- Volatility and liquidity filters
- Correlation / concentration limits
- Kill-switch status

Any failure rejects the proposal with a structured reason.

### 5. Execution Layer (Paper Mode by Default)
- Simulated order book matching
- Slippage and fee modeling
- Partial fill handling
- State reconciliation against exchange (when connected)

### 6. State, Audit, and Observability
- Append-only audit log (JSONL with HMAC chaining recommended)
- Persistent position and order state
- Metrics export (Prometheus-compatible)
- Alerting hooks (Telegram, webhook, etc.)

## Deployment Considerations
- Containerized (Docker) for reproducibility
- Multi-region redundancy for production research
- Secrets never in container images
- Network policies limiting outbound destinations
