"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#TaskSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_snow_device_management.types.task_summary

TaskSummaryList: TypeAlias = list[
    "capo_snow_device_management.types.task_summary.TaskSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TaskSummaryList:
    import capo_snow_device_management.types.task_summary

    out: TaskSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_snow_device_management.types.task_summary._deserialize_json(item)
        )
    return out
