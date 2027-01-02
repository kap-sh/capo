"""Generated from Smithy shape ``com.amazonaws.connect#PromptSearchConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.prompt_search_criteria

PromptSearchConditionList: TypeAlias = list[
    "capo_connect.types.prompt_search_criteria.PromptSearchCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PromptSearchConditionList) -> list:
    import capo_connect.types.prompt_search_criteria

    out: list = []
    for item in value:
        out.append(capo_connect.types.prompt_search_criteria._serialize_json(item))
    return out
