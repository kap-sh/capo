"""Generated from Smithy shape ``com.amazonaws.scheduler#ScheduleGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_scheduler.types.schedule_group_summary

ScheduleGroupList: TypeAlias = list[
    "capo_scheduler.types.schedule_group_summary.ScheduleGroupSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ScheduleGroupList:
    import capo_scheduler.types.schedule_group_summary

    out: ScheduleGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_scheduler.types.schedule_group_summary._deserialize_json(item))
    return out
