"""Generated from Smithy shape ``com.amazonaws.drs#UpdateRecoveryPlanExecutionStepResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_drs.errors import DeserializationError

if TYPE_CHECKING:
    import capo_drs.types.recovery_plan_execution_step


class UpdateRecoveryPlanExecutionStepResponse(TypedDict, closed=True):
    recovery_plan_execution_step: (
        "capo_drs.types.recovery_plan_execution_step.RecoveryPlanExecutionStep"
    )


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateRecoveryPlanExecutionStepResponse:
    out: UpdateRecoveryPlanExecutionStepResponse = {}  # type: ignore[typeddict-item]
    if data.get("recoveryPlanExecutionStep") is not None:
        import capo_drs.types.recovery_plan_execution_step

        out["recovery_plan_execution_step"] = (
            capo_drs.types.recovery_plan_execution_step._deserialize_json(
                data["recoveryPlanExecutionStep"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateRecoveryPlanExecutionStepResponse.recovery_plan_execution_step required"
        )
    return out
