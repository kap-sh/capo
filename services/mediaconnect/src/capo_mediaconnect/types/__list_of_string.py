"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfString``."""

from typing import TypeAlias

__listOfString: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfString) -> list:
    return list(value)


def _deserialize_json(data: list) -> __listOfString:
    return [item for item in data if item is not None]
