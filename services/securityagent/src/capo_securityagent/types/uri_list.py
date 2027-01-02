"""Generated from Smithy shape ``com.amazonaws.securityagent#UriList``."""

from typing import TypeAlias

UriList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: UriList) -> list:
    return list(value)


def _deserialize_json(data: list) -> UriList:
    return [item for item in data if item is not None]
