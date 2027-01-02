"""Generated from Smithy shape ``com.amazonaws.amplifygen3#TokenValidationList``."""

from typing import TypeAlias

TokenValidationList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: TokenValidationList) -> list:
    return list(value)


def _deserialize_json(data: list) -> TokenValidationList:
    return [item for item in data if item is not None]
