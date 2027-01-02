"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#Target``."""

from typing import TypeAlias

Target: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: Target) -> list:
    return list(value)


def _deserialize_json(data: list) -> Target:
    return [item for item in data if item is not None]
