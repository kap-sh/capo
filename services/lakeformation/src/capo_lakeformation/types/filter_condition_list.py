"""Generated from Smithy shape ``com.amazonaws.lakeformation#FilterConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.filter_condition

FilterConditionList: TypeAlias = list[
    "capo_lakeformation.types.filter_condition.FilterCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterConditionList) -> list:
    import capo_lakeformation.types.filter_condition

    out: list = []
    for item in value:
        out.append(capo_lakeformation.types.filter_condition._serialize_json(item))
    return out
