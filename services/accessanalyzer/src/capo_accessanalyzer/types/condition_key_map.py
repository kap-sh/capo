"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#ConditionKeyMap``."""

from typing import TypeAlias

ConditionKeyMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConditionKeyMap:
    out: ConditionKeyMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
