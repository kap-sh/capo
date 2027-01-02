"""Generated from Smithy shape ``com.amazonaws.deadline#TaskSearchSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.task_search_summary

TaskSearchSummaries: TypeAlias = list[
    "capo_deadline.types.task_search_summary.TaskSearchSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TaskSearchSummaries:
    import capo_deadline.types.task_search_summary

    out: TaskSearchSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.task_search_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: TaskSearchSummaries) -> list[Any]:
    import capo_deadline.types.task_search_summary

    return [
        capo_deadline.types.task_search_summary._redact_sensitive(item)
        for item in value
    ]
