# Trading Strategies by Asset Class

Strategies are implemented as independent modules that consume a normalized market snapshot and emit a structured signal. They can be backtested independently and composed under portfolio-level risk controls.

## Bitcoin (BTC)

- **Primary**: Trend-following with multi-timeframe confirmation (e.g., EMA crossovers + higher-timeframe structure).
- **Secondary**: Mean-reversion around key moving averages or volume-weighted levels during ranging regimes.
- **Filters**: Funding rate extremes, open interest spikes, realized volatility.
- **Risk**: Conservative position sizing; wider stops relative to ATR.

## Ethereum (ETH)

- Similar trend framework to BTC with additional awareness of:
  - Perpetual funding rates
  - ETH/BTC relative strength
  - On-chain metrics (optional): active addresses, gas trends
- Often exhibits higher beta; slightly tighter risk parameters than BTC.

## Major Altcoins (Top ~20 by market cap, excluding BTC/ETH)

- Relative strength / momentum ranking within the basket.
- Breakout strategies on volume confirmation.
- Correlation filters against BTC to avoid pure beta exposure.
- Dynamic position sizing based on liquidity and volatility.

## Mid- and Small-Cap Altcoins

- Higher-volatility breakout or mean-reversion strategies.
- Strict liquidity filters (minimum 24h volume, bid-ask spread).
- Smaller position sizes and tighter daily loss limits.
- Avoid holding through low-liquidity periods when possible.

## Stablecoins

- Primarily monitoring and arbitrage detection across venues or peg deviations.
- Yield / funding rate opportunities (informational).
- Very low risk allocation; used mainly for capital efficiency and hedging.

## DeFi Tokens

- Combination of technical signals and on-chain / narrative catalysts.
- Protocol-specific metrics (TVL changes, governance events, security incidents).
- Higher risk; smaller allocations and stronger drawdown controls.
- Explicit handling of smart-contract and governance risk in the decision rationale.

## Portfolio-Level Rules (Applied After Individual Strategies)

- Maximum concurrent positions
- Maximum exposure per asset class
- Correlation-aware concentration limits
- Global daily / weekly drawdown kill switches
- Volatility targeting at portfolio level

All strategy modules must pass the deterministic risk gate before any simulated or live order is considered.
