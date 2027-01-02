"""Generated from Smithy shape ``com.amazonaws.backup#GetRestoreTestingPlanOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_backup.errors import DeserializationError

if TYPE_CHECKING:
    import capo_backup.types.restore_testing_plan_for_get


class GetRestoreTestingPlanOutput(TypedDict, closed=True):
    restore_testing_plan: (
        "capo_backup.types.restore_testing_plan_for_get.RestoreTestingPlanForGet"
    )
    """<p>Specifies the body of a restore testing plan. Includes <code>RestoreTestingPlanName</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRestoreTestingPlanOutput:
    out: GetRestoreTestingPlanOutput = {}  # type: ignore[typeddict-item]
    if data.get("RestoreTestingPlan") is not None:
        import capo_backup.types.restore_testing_plan_for_get

        out["restore_testing_plan"] = (
            capo_backup.types.restore_testing_plan_for_get._deserialize_json(
                data["RestoreTestingPlan"]
            )
        )
    else:
        raise DeserializationError(
            "GetRestoreTestingPlanOutput.restore_testing_plan required"
        )
    return out
