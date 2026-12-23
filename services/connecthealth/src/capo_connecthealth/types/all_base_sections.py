"""Generated from Smithy shape ``com.amazonaws.connecthealth#AllBaseSections``."""

from typing_extensions import TypedDict


class AllBaseSections(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: AllBaseSections) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> AllBaseSections:
    out: AllBaseSections = {}  # type: ignore[typeddict-item]
    return out
