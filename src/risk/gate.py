"""Deterministic pre-trade risk gate. Pure code, no LLM involvement."""

from typing import Any, Dict, List, Tuple


class RiskGate:
    """Hard-coded risk checks that must pass before any order is considered."""

    def __init__(self, config: Dict[str, Any] | None = None):
        self.config = config or {
            "max_position_pct": 0.05,       # 5% of equity max single position
            "max_portfolio_heat": 0.25,     # 25% total exposure
            "max_daily_drawdown": 0.03,     # 3% daily loss limit
            "min_liquidity_usd": 100_000,   # example filter
        }

    def evaluate(
        self,
        proposal: Dict[str, Any],
        portfolio_state: Dict[str, Any],
        market_context: Dict[str, Any],
    ) -> Tuple[bool, List[str]]:
        """
        Returns (approved: bool, reasons: list of rejection reasons).
        """
        reasons: List[str] = []

        size_hint = proposal.get("size_hint", 0.0)
        if size_hint > self.config["max_position_pct"]:
            reasons.append(f"Position size {size_hint:.2%} exceeds max {self.config['max_position_pct']:.2%}")

        current_heat = portfolio_state.get("current_heat", 0.0)
        if current_heat + size_hint > self.config["max_portfolio_heat"]:
            reasons.append("Would exceed maximum portfolio heat")

        daily_pnl = portfolio_state.get("daily_pnl_pct", 0.0)
        if daily_pnl < -self.config["max_daily_drawdown"]:
            reasons.append("Daily drawdown limit already breached")

        # Additional checks (liquidity, volatility, correlation, kill-switch) can be added here

        approved = len(reasons) == 0
        return approved, reasons
