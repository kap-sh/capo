"""Generated from Smithy shape ``com.amazonaws.connect#RulesSearchConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.rules_search_criteria

RulesSearchConditionList: TypeAlias = list[
    "capo_connect.types.rules_search_criteria.RulesSearchCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RulesSearchConditionList) -> list:
    import capo_connect.types.rules_search_criteria

    out: list = []
    for item in value:
        out.append(capo_connect.types.rules_search_criteria._serialize_json(item))
    return out
