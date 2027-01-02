"""Generated from Smithy shape ``com.amazonaws.backup#RestoreTestingPlans``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.restore_testing_plan_for_list

RestoreTestingPlans: TypeAlias = list[
    "capo_backup.types.restore_testing_plan_for_list.RestoreTestingPlanForList"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RestoreTestingPlans:
    import capo_backup.types.restore_testing_plan_for_list

    out: RestoreTestingPlans = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup.types.restore_testing_plan_for_list._deserialize_json(item)
        )
    return out
