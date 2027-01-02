"""Generated from Smithy shape ``com.amazonaws.mediatailor#Audiences``."""

from typing import TypeAlias

Audiences: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: Audiences) -> list:
    return list(value)


def _deserialize_json(data: list) -> Audiences:
    return [item for item in data if item is not None]
