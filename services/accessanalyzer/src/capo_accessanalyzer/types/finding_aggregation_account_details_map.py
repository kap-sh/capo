"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#FindingAggregationAccountDetailsMap``."""

from typing import TypeAlias

FindingAggregationAccountDetailsMap: TypeAlias = dict["str", "int"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingAggregationAccountDetailsMap:
    out: FindingAggregationAccountDetailsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
