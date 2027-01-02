"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#PerformanceMonitorQueryType``."""

from typing import Literal, TypeAlias

PerformanceMonitorQueryType: TypeAlias = Literal["TOP_PATHS",]


# --- restJson1 ser/de ---
def _serialize_json(value: PerformanceMonitorQueryType) -> str:
    return value
