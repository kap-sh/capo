"""Generated from Smithy shape ``com.amazonaws.athena#StopQueryExecutionOutput``."""

from typing_extensions import TypedDict


class StopQueryExecutionOutput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: StopQueryExecutionOutput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> StopQueryExecutionOutput:
    out: StopQueryExecutionOutput = {}  # type: ignore[typeddict-item]
    return out
