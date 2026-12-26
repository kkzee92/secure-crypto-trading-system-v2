"""Simple append-only audit logging helper (educational)."""

import json
import logging
from datetime import datetime, timezone
from typing import Any, Dict

logger = logging.getLogger(__name__)


def log_event(event_type: str, payload: Dict[str, Any], correlation_id: str | None = None) -> None:
    """Append a structured event to the audit trail."""
    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": event_type,
        "correlation_id": correlation_id,
        "payload": payload,
    }
    # In production: write to append-only file or database with HMAC chaining / signing
    logger.info("AUDIT %s", json.dumps(record, default=str))
