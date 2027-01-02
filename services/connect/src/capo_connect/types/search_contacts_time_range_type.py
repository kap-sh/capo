"""Generated from Smithy shape ``com.amazonaws.connect#SearchContactsTimeRangeType``."""

from typing import Literal, TypeAlias

SearchContactsTimeRangeType: TypeAlias = Literal[
    "INITIATION_TIMESTAMP",
    "SCHEDULED_TIMESTAMP",
    "CONNECTED_TO_AGENT_TIMESTAMP",
    "DISCONNECT_TIMESTAMP",
    "ENQUEUE_TIMESTAMP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchContactsTimeRangeType) -> str:
    return value
