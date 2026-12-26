"""Entry point for paper-trading simulation mode."""

import argparse
import logging
from typing import Optional

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger(__name__)


def main(mode: str = "paper", strategy: Optional[str] = None) -> None:
    logger.info("Starting Secure Crypto Trading System v2 in %s mode", mode)
    if mode != "paper":
        logger.warning("Only paper mode is implemented in this educational framework.")
        return

    logger.info("Selected strategy: %s", strategy or "default")
    logger.info("Risk gates active. No live orders will be placed.")
    # TODO: Wire up data ingestion, strategy modules, risk gate, and paper execution
    logger.info("Simulation complete (stub). Extend modules under src/ for full functionality.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Secure Crypto Trading System")
    parser.add_argument("--mode", default="paper", choices=["paper"], help="Run mode")
    parser.add_argument("--strategy", default=None, help="Strategy name (e.g. btc_trend)")
    args = parser.parse_args()
    main(mode=args.mode, strategy=args.strategy)
