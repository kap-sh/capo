"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#PropertySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.property_summary

PropertySummaries: TypeAlias = list[
    "capo_iottwinmaker.types.property_summary.PropertySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PropertySummaries:
    import capo_iottwinmaker.types.property_summary

    out: PropertySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iottwinmaker.types.property_summary._deserialize_json(item))
    return out
