"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#PerformanceConfigLatency``."""

from typing import Literal, TypeAlias

PerformanceConfigLatency: TypeAlias = Literal[
    "standard",
    "optimized",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PerformanceConfigLatency) -> str:
    return value
