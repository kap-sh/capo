"""Generated from Smithy shape ``com.amazonaws.internetmonitor#QueryRow``."""

from typing import TypeAlias

QueryRow: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueryRow:
    return [item for item in data if item is not None]
