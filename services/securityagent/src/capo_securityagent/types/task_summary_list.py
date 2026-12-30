"""Generated from Smithy shape ``com.amazonaws.securityagent#TaskSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.task_summary

TaskSummaryList: TypeAlias = list["capo_securityagent.types.task_summary.TaskSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TaskSummaryList:
    import capo_securityagent.types.task_summary

    out: TaskSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.task_summary.deserialize_json(item))
    return out
