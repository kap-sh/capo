"""Generated from Smithy shape ``com.amazonaws.elementalinference#ScheduleActionOperations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elementalinference.types.schedule_action_operation

ScheduleActionOperations: TypeAlias = list[
    "capo_elementalinference.types.schedule_action_operation.ScheduleActionOperation"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ScheduleActionOperations) -> list:
    import capo_elementalinference.types.schedule_action_operation

    out: list = []
    for item in value:
        out.append(
            capo_elementalinference.types.schedule_action_operation._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> ScheduleActionOperations:
    import capo_elementalinference.types.schedule_action_operation

    out: ScheduleActionOperations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elementalinference.types.schedule_action_operation._deserialize_json(
                item
            )
        )
    return out
