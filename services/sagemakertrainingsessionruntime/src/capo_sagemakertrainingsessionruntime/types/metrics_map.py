"""Generated from Smithy shape ``com.amazonaws.sagemakertrainingsessionruntime#MetricsMap``."""

from typing import TypeAlias

MetricsMap: TypeAlias = dict["str", "float"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MetricsMap:
    out: MetricsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = float(value)
    return out
