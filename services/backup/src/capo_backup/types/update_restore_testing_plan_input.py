"""Generated from Smithy shape ``com.amazonaws.backup#UpdateRestoreTestingPlanInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup.types.restore_testing_plan_for_update


class UpdateRestoreTestingPlanInput(TypedDict, closed=True):
    restore_testing_plan: (
        "capo_backup.types.restore_testing_plan_for_update.RestoreTestingPlanForUpdate"
    )
    """<p>Specifies the body of a restore testing plan.</p>"""
    restore_testing_plan_name: "str"
    """<p>The name of the restore testing plan name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateRestoreTestingPlanInput) -> dict:
    out: dict = {}
    import capo_backup.types.restore_testing_plan_for_update

    out["RestoreTestingPlan"] = (
        capo_backup.types.restore_testing_plan_for_update._serialize_json(
            value["restore_testing_plan"]
        )
    )
    return out
