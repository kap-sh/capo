"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#MonitorMetric``."""

from typing import Literal, TypeAlias

MonitorMetric: TypeAlias = Literal[
    "ROUND_TRIP_TIME",
    "TIMEOUTS",
    "RETRANSMISSIONS",
    "DATA_TRANSFERRED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MonitorMetric) -> str:
    return value
