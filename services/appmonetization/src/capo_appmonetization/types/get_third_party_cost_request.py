"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetThirdPartyCostRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.third_party_cost_id


class GetThirdPartyCostRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    cost_id: "capo_appmonetization.types.third_party_cost_id.ThirdPartyCostId"
    """The ID of the cost to return."""


# --- restJson1 ser/de ---
def serialize_json(value: GetThirdPartyCostRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetThirdPartyCostRequest:
    out: GetThirdPartyCostRequest = {}  # type: ignore[typeddict-item]
    return out
