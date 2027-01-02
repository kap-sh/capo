"""Generated from Smithy shape ``com.amazonaws.lambda#StopDurableExecutionsByFunctionStatusFilter``."""

from typing import Literal, TypeAlias, cast

"""<p>An execution status that <code>StopDurableExecutionsByFunction</code> can stop.</p>"""
StopDurableExecutionsByFunctionStatusFilter: TypeAlias = Literal[
    "RUNNING",
    "PAUSED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: StopDurableExecutionsByFunctionStatusFilter) -> str:
    return value


def _deserialize_json(data: str) -> StopDurableExecutionsByFunctionStatusFilter:
    return cast(StopDurableExecutionsByFunctionStatusFilter, data)
