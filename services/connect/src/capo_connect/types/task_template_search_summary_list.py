"""Generated from Smithy shape ``com.amazonaws.connect#TaskTemplateSearchSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.task_template_search_summary

TaskTemplateSearchSummaryList: TypeAlias = list[
    "capo_connect.types.task_template_search_summary.TaskTemplateSearchSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TaskTemplateSearchSummaryList:
    import capo_connect.types.task_template_search_summary

    out: TaskTemplateSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.task_template_search_summary._deserialize_json(item)
        )
    return out
