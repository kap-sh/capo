"""Generated from Smithy shape ``com.amazonaws.connect#TaskTemplateSearchConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.task_template_search_criteria

TaskTemplateSearchConditionList: TypeAlias = list[
    "capo_connect.types.task_template_search_criteria.TaskTemplateSearchCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TaskTemplateSearchConditionList) -> list:
    import capo_connect.types.task_template_search_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.task_template_search_criteria._serialize_json(item)
        )
    return out
