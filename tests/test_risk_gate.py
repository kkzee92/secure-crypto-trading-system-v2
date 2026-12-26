"""Basic unit tests for the risk gate."""

import pytest
from src.risk.gate import RiskGate


def test_risk_gate_approves_small_position():
    gate = RiskGate()
    proposal = {"size_hint": 0.02, "action": "buy"}
    portfolio = {"current_heat": 0.05, "daily_pnl_pct": 0.01}
    market = {}
    approved, reasons = gate.evaluate(proposal, portfolio, market)
    assert approved is True
    assert reasons == []


def test_risk_gate_rejects_oversized_position():
    gate = RiskGate()
    proposal = {"size_hint": 0.10, "action": "buy"}
    portfolio = {"current_heat": 0.0, "daily_pnl_pct": 0.0}
    market = {}
    approved, reasons = gate.evaluate(proposal, portfolio, market)
    assert approved is False
    assert any("exceeds max" in r for r in reasons)


def test_risk_gate_rejects_on_drawdown():
    gate = RiskGate()
    proposal = {"size_hint": 0.01, "action": "buy"}
    portfolio = {"current_heat": 0.0, "daily_pnl_pct": -0.05}
    market = {}
    approved, reasons = gate.evaluate(proposal, portfolio, market)
    assert approved is False
    assert any("drawdown" in r.lower() for r in reasons)
