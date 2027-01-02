"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#WorkloadInsightsMetric``."""

from typing import Literal, TypeAlias

WorkloadInsightsMetric: TypeAlias = Literal[
    "TIMEOUTS",
    "RETRANSMISSIONS",
    "DATA_TRANSFERRED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WorkloadInsightsMetric) -> str:
    return value
