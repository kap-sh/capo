"""Generated from Smithy shape ``com.amazonaws.continuum#UriList``."""

from typing import TypeAlias

UriList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def serialize_json(value: UriList) -> list:
    return list(value)


def deserialize_json(data: list) -> UriList:
    return [item for item in data if item is not None]
