"""Generated from Smithy shape ``com.amazonaws.athena#DeleteWorkGroupOutput``."""

from typing_extensions import TypedDict


class DeleteWorkGroupOutput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: DeleteWorkGroupOutput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteWorkGroupOutput:
    out: DeleteWorkGroupOutput = {}  # type: ignore[typeddict-item]
    return out
