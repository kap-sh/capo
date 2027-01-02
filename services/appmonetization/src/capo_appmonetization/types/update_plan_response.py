"""Generated from Smithy shape ``com.amazonaws.appmonetization#UpdatePlanResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.plan


class UpdatePlanResponse(TypedDict, closed=True):
    plan: "capo_appmonetization.types.plan.Plan"
    """The updated plan."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdatePlanResponse:
    out: UpdatePlanResponse = {}  # type: ignore[typeddict-item]
    if data.get("plan") is not None:
        import capo_appmonetization.types.plan

        out["plan"] = capo_appmonetization.types.plan._deserialize_json(data["plan"])
    else:
        raise DeserializationError("UpdatePlanResponse.plan required")
    return out
