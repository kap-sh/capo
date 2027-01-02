"""Generated from Smithy shape ``com.amazonaws.sagemakerjobruntime#DoubleList``."""

from typing import TypeAlias

DoubleList: TypeAlias = list["float"]


# --- restJson1 ser/de ---
def _serialize_json(value: DoubleList) -> list:
    return [
        (
            "NaN"
            if item != item
            else "Infinity"
            if item == float("inf")
            else "-Infinity"
            if item == float("-inf")
            else item
        )
        for item in value
    ]
