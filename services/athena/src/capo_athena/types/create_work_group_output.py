"""Generated from Smithy shape ``com.amazonaws.athena#CreateWorkGroupOutput``."""

from typing_extensions import TypedDict


class CreateWorkGroupOutput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: CreateWorkGroupOutput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CreateWorkGroupOutput:
    out: CreateWorkGroupOutput = {}  # type: ignore[typeddict-item]
    return out
