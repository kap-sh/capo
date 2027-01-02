"""Generated from Smithy shape ``com.amazonaws.connectcases#EmptyOperandValue``."""

from typing_extensions import TypedDict


class EmptyOperandValue(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def _serialize_json(value: EmptyOperandValue) -> dict:
    out: dict = {}
    return out


def _deserialize_json(data: dict) -> EmptyOperandValue:
    out: EmptyOperandValue = {}  # type: ignore[typeddict-item]
    return out
