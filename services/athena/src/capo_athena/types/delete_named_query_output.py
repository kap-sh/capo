"""Generated from Smithy shape ``com.amazonaws.athena#DeleteNamedQueryOutput``."""

from typing_extensions import TypedDict


class DeleteNamedQueryOutput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: DeleteNamedQueryOutput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteNamedQueryOutput:
    out: DeleteNamedQueryOutput = {}  # type: ignore[typeddict-item]
    return out
