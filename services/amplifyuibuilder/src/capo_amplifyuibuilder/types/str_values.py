"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#StrValues``."""

from typing import TypeAlias

StrValues: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: StrValues) -> list:
    return list(value)


def _deserialize_json(data: list) -> StrValues:
    return [item for item in data if item is not None]
