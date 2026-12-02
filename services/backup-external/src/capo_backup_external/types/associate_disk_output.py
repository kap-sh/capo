"""Generated from Smithy shape ``com.amazonaws.backupexternal#AssociateDiskOutput``."""

from typing_extensions import TypedDict


class AssociateDiskOutput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: AssociateDiskOutput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> AssociateDiskOutput:
    out: AssociateDiskOutput = {}  # type: ignore[typeddict-item]
    return out
