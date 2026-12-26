"""Lightweight multi-agent orchestrator placeholder.

Agents propose insights only. Final decisions pass through the deterministic risk gate.
"""

from typing import Any, Dict, List


class AgentOrchestrator:
    """Coordinates specialist agents and produces a consolidated proposal."""

    def __init__(self):
        self.agents: List[str] = ["technical", "risk_context", "market_structure"]

    def run(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        """Run agents and return a consolidated proposal (stub)."""
        # In a full implementation, each agent would be invoked here
        # and their outputs merged under explicit rules.
        return {
            "action": "hold",
            "confidence": 0.0,
            "size_hint": 0.0,
            "rationale": "Orchestrator stub — implement specialist agents",
            "agent_outputs": {name: "not_implemented" for name in self.agents},
        }
