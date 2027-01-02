"""Generated from Smithy shape ``com.amazonaws.connect#PredefinedAttributeSearchSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.predefined_attribute

PredefinedAttributeSearchSummaryList: TypeAlias = list[
    "capo_connect.types.predefined_attribute.PredefinedAttribute"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PredefinedAttributeSearchSummaryList:
    import capo_connect.types.predefined_attribute

    out: PredefinedAttributeSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.predefined_attribute._deserialize_json(item))
    return out
