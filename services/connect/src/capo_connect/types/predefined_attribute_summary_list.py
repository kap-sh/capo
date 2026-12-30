"""Generated from Smithy shape ``com.amazonaws.connect#PredefinedAttributeSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.predefined_attribute_summary

PredefinedAttributeSummaryList: TypeAlias = list[
    "capo_connect.types.predefined_attribute_summary.PredefinedAttributeSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> PredefinedAttributeSummaryList:
    import capo_connect.types.predefined_attribute_summary

    out: PredefinedAttributeSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.predefined_attribute_summary.deserialize_json(item)
        )
    return out
