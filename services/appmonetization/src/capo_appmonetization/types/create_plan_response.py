"""Generated from Smithy shape ``com.amazonaws.appmonetization#CreatePlanResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.plan


class CreatePlanResponse(TypedDict, closed=True):
    plan: "capo_appmonetization.types.plan.Plan"
    """The newly created plan, carrying its server-generated planId. It exists on the draft (DRAFT) offering until it is published."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePlanResponse:
    out: CreatePlanResponse = {}  # type: ignore[typeddict-item]
    if data.get("plan") is not None:
        import capo_appmonetization.types.plan

        out["plan"] = capo_appmonetization.types.plan._deserialize_json(data["plan"])
    else:
        raise DeserializationError("CreatePlanResponse.plan required")
    return out
