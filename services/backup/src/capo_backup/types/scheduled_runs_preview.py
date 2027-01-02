"""Generated from Smithy shape ``com.amazonaws.backup#ScheduledRunsPreview``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.scheduled_plan_execution_member

ScheduledRunsPreview: TypeAlias = list[
    "capo_backup.types.scheduled_plan_execution_member.ScheduledPlanExecutionMember"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ScheduledRunsPreview:
    import capo_backup.types.scheduled_plan_execution_member

    out: ScheduledRunsPreview = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup.types.scheduled_plan_execution_member._deserialize_json(item)
        )
    return out
