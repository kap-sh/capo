"""Generated from Smithy shape ``com.amazonaws.appmonetization#DeleteThirdPartyCostRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.third_party_cost_id


class DeleteThirdPartyCostRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    cost_id: "capo_appmonetization.types.third_party_cost_id.ThirdPartyCostId"
    """The ID of the cost to remove."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteThirdPartyCostRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteThirdPartyCostRequest:
    out: DeleteThirdPartyCostRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("costId") is not None:
        out["cost_id"] = data["costId"]
    else:
        out["cost_id"] = ""
    return out
