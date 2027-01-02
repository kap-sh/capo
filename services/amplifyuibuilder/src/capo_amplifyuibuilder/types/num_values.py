"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#NumValues``."""

from typing import TypeAlias

NumValues: TypeAlias = list["int"]


# --- restJson1 ser/de ---
def _serialize_json(value: NumValues) -> list:
    return list(value)


def _deserialize_json(data: list) -> NumValues:
    return [item for item in data if item is not None]
