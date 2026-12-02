"""Generated from Smithy shape ``com.amazonaws.athena#CreatePreparedStatementOutput``."""

from typing_extensions import TypedDict


class CreatePreparedStatementOutput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: CreatePreparedStatementOutput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CreatePreparedStatementOutput:
    out: CreatePreparedStatementOutput = {}  # type: ignore[typeddict-item]
    return out
