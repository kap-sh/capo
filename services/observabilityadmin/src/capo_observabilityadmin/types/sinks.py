"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#Sinks``."""

from typing import TypeAlias

Sinks: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Sinks:
    return [item for item in data if item is not None]
