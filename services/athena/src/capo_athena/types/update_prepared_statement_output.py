"""Generated from Smithy shape ``com.amazonaws.athena#UpdatePreparedStatementOutput``."""

from typing_extensions import TypedDict


class UpdatePreparedStatementOutput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: UpdatePreparedStatementOutput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> UpdatePreparedStatementOutput:
    out: UpdatePreparedStatementOutput = {}  # type: ignore[typeddict-item]
    return out
