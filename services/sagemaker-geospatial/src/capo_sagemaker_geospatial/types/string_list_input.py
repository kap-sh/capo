"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#StringListInput``."""

from typing import TypeAlias

StringListInput: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: StringListInput) -> list:
    return list(value)


def _deserialize_json(data: list) -> StringListInput:
    return [item for item in data if item is not None]
