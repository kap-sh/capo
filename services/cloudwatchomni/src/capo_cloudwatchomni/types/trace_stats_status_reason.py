"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TraceStatsStatusReason``."""

from typing import Literal, TypeAlias, cast

"""The reason a run's trace stats are UNAVAILABLE."""
TraceStatsStatusReason: TypeAlias = Literal[
    "NO_TRACES",
    "SPANS_NOT_FOUND",
    "ACCESS_DENIED",
    "SCAN_LIMIT",
    "QUERY_FAILED",
    "INTERNAL_ERROR",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraceStatsStatusReason) -> str:
    return value


def deserialize_cbor(data: str) -> TraceStatsStatusReason:
    return cast(TraceStatsStatusReason, data)
