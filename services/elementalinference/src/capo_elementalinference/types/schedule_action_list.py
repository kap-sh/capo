"""Generated from Smithy shape ``com.amazonaws.elementalinference#ScheduleActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elementalinference.types.schedule_action

ScheduleActionList: TypeAlias = list[
    "capo_elementalinference.types.schedule_action.ScheduleAction"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ScheduleActionList:
    import capo_elementalinference.types.schedule_action

    out: ScheduleActionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elementalinference.types.schedule_action._deserialize_json(item)
        )
    return out
