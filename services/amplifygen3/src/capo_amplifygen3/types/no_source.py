"""Generated from Smithy shape ``com.amazonaws.amplifygen3#NoSource``."""

from typing_extensions import TypedDict


class NoSource(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: NoSource) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> NoSource:
    out: NoSource = {}  # type: ignore[typeddict-item]
    return out
