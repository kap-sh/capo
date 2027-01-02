"""Generated from Smithy shape ``com.amazonaws.connect#AvailableNumbersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.available_number_summary

AvailableNumbersList: TypeAlias = list[
    "capo_connect.types.available_number_summary.AvailableNumberSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AvailableNumbersList:
    import capo_connect.types.available_number_summary

    out: AvailableNumbersList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.available_number_summary._deserialize_json(item))
    return out
