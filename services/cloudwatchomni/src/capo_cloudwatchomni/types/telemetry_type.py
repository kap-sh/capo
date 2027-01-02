"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TelemetryType``."""

from typing import Literal, TypeAlias

"""The type of telemetry data."""
TelemetryType: TypeAlias = Literal[
    "LOGS",
    "TRACES",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TelemetryType) -> str:
    return value
