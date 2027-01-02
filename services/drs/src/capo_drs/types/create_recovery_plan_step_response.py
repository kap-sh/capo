"""Generated from Smithy shape ``com.amazonaws.drs#CreateRecoveryPlanStepResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_drs.errors import DeserializationError

if TYPE_CHECKING:
    import capo_drs.types.recovery_plan_step


class CreateRecoveryPlanStepResponse(TypedDict, closed=True):
    recovery_plan_step: "capo_drs.types.recovery_plan_step.RecoveryPlanStep"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRecoveryPlanStepResponse:
    out: CreateRecoveryPlanStepResponse = {}  # type: ignore[typeddict-item]
    if data.get("recoveryPlanStep") is not None:
        import capo_drs.types.recovery_plan_step

        out["recovery_plan_step"] = capo_drs.types.recovery_plan_step._deserialize_json(
            data["recoveryPlanStep"]
        )
    else:
        raise DeserializationError(
            "CreateRecoveryPlanStepResponse.recovery_plan_step required"
        )
    return out
