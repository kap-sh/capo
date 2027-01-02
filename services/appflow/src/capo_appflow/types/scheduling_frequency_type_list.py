"""Generated from Smithy shape ``com.amazonaws.appflow#SchedulingFrequencyTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.schedule_frequency_type

SchedulingFrequencyTypeList: TypeAlias = list[
    "capo_appflow.types.schedule_frequency_type.ScheduleFrequencyType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SchedulingFrequencyTypeList:
    import capo_appflow.types.schedule_frequency_type

    out: SchedulingFrequencyTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.schedule_frequency_type._deserialize_json(item))
    return out
