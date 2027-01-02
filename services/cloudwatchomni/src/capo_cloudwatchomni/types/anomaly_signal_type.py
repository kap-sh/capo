"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AnomalySignalType``."""

from typing import Literal, TypeAlias, cast

"""The telemetry signal type in which an anomaly was detected. These values are lowercase, and the context graph signal types are uppercase."""
AnomalySignalType: TypeAlias = Literal[
    "logs",
    "metrics",
    "traces",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AnomalySignalType) -> str:
    return value


def _deserialize_cbor(data: str) -> AnomalySignalType:
    return cast(AnomalySignalType, data)
