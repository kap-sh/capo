"""Generated from Smithy shape ``com.amazonaws.drs#CreateRecoveryPlanResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_drs.errors import DeserializationError

if TYPE_CHECKING:
    import capo_drs.types.recovery_plan


class CreateRecoveryPlanResponse(TypedDict, closed=True):
    recovery_plan: "capo_drs.types.recovery_plan.RecoveryPlan"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRecoveryPlanResponse:
    out: CreateRecoveryPlanResponse = {}  # type: ignore[typeddict-item]
    if data.get("recoveryPlan") is not None:
        import capo_drs.types.recovery_plan

        out["recovery_plan"] = capo_drs.types.recovery_plan._deserialize_json(
            data["recoveryPlan"]
        )
    else:
        raise DeserializationError("CreateRecoveryPlanResponse.recovery_plan required")
    return out


def _redact_sensitive(value: CreateRecoveryPlanResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "recovery_plan" in value:
        import capo_drs.types.recovery_plan

        out["recovery_plan"] = capo_drs.types.recovery_plan._redact_sensitive(
            value["recovery_plan"]
        )
    return out
