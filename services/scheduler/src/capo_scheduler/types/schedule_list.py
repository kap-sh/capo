"""Generated from Smithy shape ``com.amazonaws.scheduler#ScheduleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_scheduler.types.schedule_summary

ScheduleList: TypeAlias = list["capo_scheduler.types.schedule_summary.ScheduleSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ScheduleList:
    import capo_scheduler.types.schedule_summary

    out: ScheduleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_scheduler.types.schedule_summary.deserialize_json(item))
    return out
