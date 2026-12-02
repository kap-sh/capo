"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TraceMetricName``."""

from typing import Literal, TypeAlias, cast

"""A per-case metric that trace stats report."""
TraceMetricName: TypeAlias = Literal[
    "MODEL_CALLS",
    "TOOL_CALLS",
    "INPUT_TOKENS",
    "OUTPUT_TOKENS",
    "TURN_LATENCY_MS",
    "FAILED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraceMetricName) -> str:
    return value


def deserialize_cbor(data: str) -> TraceMetricName:
    return cast(TraceMetricName, data)
