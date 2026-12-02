"""Generated from Smithy shape ``com.amazonaws.athena#DeletePreparedStatementOutput``."""

from typing_extensions import TypedDict


class DeletePreparedStatementOutput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: DeletePreparedStatementOutput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeletePreparedStatementOutput:
    out: DeletePreparedStatementOutput = {}  # type: ignore[typeddict-item]
    return out
