"""Generated from Smithy shape ``com.amazonaws.appmonetization#MarginList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.margin_fraction

MarginList: TypeAlias = list[
    "capo_appmonetization.types.margin_fraction.MarginFraction"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MarginList) -> list:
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
