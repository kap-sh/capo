"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationSeverity``."""

from typing import Literal, TypeAlias, cast

"""The severity level assigned to an observation. These values are uppercase, and anomaly severities (Severity) are lowercase."""
ObservationSeverity: TypeAlias = Literal[
    "LOW",
    "MEDIUM",
    "HIGH",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ObservationSeverity) -> str:
    return value


def _deserialize_cbor(data: str) -> ObservationSeverity:
    return cast(ObservationSeverity, data)
