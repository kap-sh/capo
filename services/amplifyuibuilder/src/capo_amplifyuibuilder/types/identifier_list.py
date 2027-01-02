"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#IdentifierList``."""

from typing import TypeAlias

IdentifierList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: IdentifierList) -> list:
    return list(value)


def _deserialize_json(data: list) -> IdentifierList:
    return [item for item in data if item is not None]
