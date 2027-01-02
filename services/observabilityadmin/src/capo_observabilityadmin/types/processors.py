"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#Processors``."""

from typing import TypeAlias

Processors: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Processors:
    return [item for item in data if item is not None]
