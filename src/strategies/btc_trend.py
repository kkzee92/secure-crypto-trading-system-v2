"""Example BTC trend-following strategy template."""

from typing import Any, Dict
from .base import BaseStrategy


class BTCTrendStrategy(BaseStrategy):
    """Multi-timeframe trend strategy for Bitcoin (educational template)."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        # Placeholder logic — replace with real indicator calculations
        close = market_snapshot.get("close", 0)
        ema_fast = market_snapshot.get("ema_fast", close)
        ema_slow = market_snapshot.get("ema_slow", close)

        if ema_fast > ema_slow and close > ema_fast:
            action = "buy"
            confidence = 0.65
            rationale = "Fast EMA above slow EMA with price confirmation (uptrend)"
        elif ema_fast < ema_slow and close < ema_fast:
            action = "sell"
            confidence = 0.60
            rationale = "Fast EMA below slow EMA with price confirmation (downtrend)"
        else:
            action = "hold"
            confidence = 0.3
            rationale = "No clear trend alignment"

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": 0.02,  # 2% of equity suggestion — risk gate will enforce limits
            "rationale": rationale,
            "metadata": {"asset_class": "BTC", "style": "trend"},
        }
