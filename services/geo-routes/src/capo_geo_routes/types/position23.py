"""Generated from Smithy shape ``com.amazonaws.georoutes#Position23``."""

from typing import TypeAlias

Position23: TypeAlias = list["float"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Position23:
    return [float(item) for item in data if item is not None]
