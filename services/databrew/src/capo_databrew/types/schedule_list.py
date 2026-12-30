"""Generated from Smithy shape ``com.amazonaws.databrew#ScheduleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.schedule

ScheduleList: TypeAlias = list["capo_databrew.types.schedule.Schedule"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ScheduleList:
    import capo_databrew.types.schedule

    out: ScheduleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_databrew.types.schedule.deserialize_json(item))
    return out
