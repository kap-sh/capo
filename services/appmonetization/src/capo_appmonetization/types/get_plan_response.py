"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetPlanResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.plan


class GetPlanResponse(TypedDict, closed=True):
    plan: "capo_appmonetization.types.plan.Plan"
    """The requested plan."""


# --- restJson1 ser/de ---
def serialize_json(value: GetPlanResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.plan

    out["plan"] = capo_appmonetization.types.plan.serialize_json(value["plan"])
    return out


def deserialize_json(data: dict) -> GetPlanResponse:
    out: GetPlanResponse = {}  # type: ignore[typeddict-item]
    if data.get("plan") is not None:
        import capo_appmonetization.types.plan

        out["plan"] = capo_appmonetization.types.plan.deserialize_json(data["plan"])
    else:
        raise DeserializationError("GetPlanResponse.plan required")
    return out
