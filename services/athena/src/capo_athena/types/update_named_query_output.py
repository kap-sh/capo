"""Generated from Smithy shape ``com.amazonaws.athena#UpdateNamedQueryOutput``."""

from typing_extensions import TypedDict


class UpdateNamedQueryOutput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: UpdateNamedQueryOutput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> UpdateNamedQueryOutput:
    out: UpdateNamedQueryOutput = {}  # type: ignore[typeddict-item]
    return out
