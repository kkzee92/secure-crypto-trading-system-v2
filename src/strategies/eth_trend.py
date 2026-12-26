"""ETH trend strategy with funding rate awareness (template)."""

from typing import Any, Dict
from .base import BaseStrategy


class ETHTrendStrategy(BaseStrategy):
    """Trend strategy for Ethereum with funding rate filter."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        close = market_snapshot.get("close", 0)
        ema_fast = market_snapshot.get("ema_fast", close)
        ema_slow = market_snapshot.get("ema_slow", close)
        funding = market_snapshot.get("funding_rate", 0.0)

        # Basic trend
        if ema_fast > ema_slow and close > ema_fast:
            action = "buy"
            confidence = 0.62
            rationale = "Uptrend confirmed"
        elif ema_fast < ema_slow:
            action = "sell"
            confidence = 0.58
            rationale = "Downtrend confirmed"
        else:
            action = "hold"
            confidence = 0.25
            rationale = "No clear trend"

        # Funding rate adjustment (extreme positive funding can reduce long confidence)
        if funding > 0.0005 and action == "buy":
            confidence *= 0.7
            rationale += " | High positive funding reduces long conviction"

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": 0.015,
            "rationale": rationale,
            "metadata": {"asset_class": "ETH", "style": "trend+funding"},
        }
