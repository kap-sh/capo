"""Generated from Smithy shape ``com.amazonaws.connect#PredefinedAttributeSearchConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.predefined_attribute_search_criteria

PredefinedAttributeSearchConditionList: TypeAlias = list[
    "capo_connect.types.predefined_attribute_search_criteria.PredefinedAttributeSearchCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PredefinedAttributeSearchConditionList) -> list:
    import capo_connect.types.predefined_attribute_search_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.predefined_attribute_search_criteria._serialize_json(
                item
            )
        )
    return out
