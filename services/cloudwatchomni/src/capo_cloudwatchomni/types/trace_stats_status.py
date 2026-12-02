"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TraceStatsStatus``."""

from typing import Literal, TypeAlias, cast

"""The status of a run's trace stats."""
TraceStatsStatus: TypeAlias = Literal[
    "PENDING",
    "AVAILABLE",
    "UNAVAILABLE",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraceStatsStatus) -> str:
    return value


def deserialize_cbor(data: str) -> TraceStatsStatus:
    return cast(TraceStatsStatus, data)
