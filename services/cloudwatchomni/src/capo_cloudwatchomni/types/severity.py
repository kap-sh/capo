"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#Severity``."""

from typing import Literal, TypeAlias, cast

"""Severity levels for detected anomalies. These values are lowercase, and observation severities (ObservationSeverity) are uppercase. Anomalies also carry an info level, which observations do not."""
Severity: TypeAlias = Literal[
    "info",
    "low",
    "medium",
    "high",
    "critical",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Severity) -> str:
    return value


def _deserialize_cbor(data: str) -> Severity:
    return cast(Severity, data)
