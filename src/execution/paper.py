"""Paper / simulated execution engine (stub)."""

from typing import Any, Dict
import logging

logger = logging.getLogger(__name__)


class PaperExecutor:
    """Simulates order execution with basic slippage and fee modeling."""

    def __init__(self, fee_rate: float = 0.001, slippage_bps: float = 5.0):
        self.fee_rate = fee_rate
        self.slippage_bps = slippage_bps

    def execute(self, proposal: Dict[str, Any], market_price: float) -> Dict[str, Any]:
        """Simulate a fill."""
        action = proposal.get("action", "hold")
        if action == "hold":
            return {"status": "skipped", "reason": "hold signal"}

        # Simple slippage model
        slip = market_price * (self.slippage_bps / 10000)
        fill_price = market_price + slip if action == "buy" else market_price - slip
        fee = abs(proposal.get("size_hint", 0)) * fill_price * self.fee_rate

        result = {
            "status": "filled",
            "action": action,
            "fill_price": fill_price,
            "fee": fee,
            "simulated": True,
        }
        logger.info("Paper fill: %s", result)
        return result
