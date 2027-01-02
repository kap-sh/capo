"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#UpdateOmniDashboardInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.dashboard_id
    import capo_cloudwatchomni.types.space_id


class UpdateOmniDashboardInput(TypedDict, closed=True):
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The unique ID of the space."""
    dashboard_id: "capo_cloudwatchomni.types.dashboard_id.DashboardId"
    """The unique ID of the dashboard."""
    body: NotRequired["str"]
    """The new dashboard definition, as a JSON document. Maximum 1 MiB. Omit to leave unchanged."""
    name: NotRequired["str"]
    """A new name for the dashboard. Omit to leave unchanged."""
    description: NotRequired["str"]
    """A new description of the dashboard. Omit to leave unchanged."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateOmniDashboardInput) -> dict:
    out: dict = {}
    out["spaceId"] = value["space_id"]
    out["dashboardId"] = value["dashboard_id"]
    if "body" in value:
        out["body"] = value["body"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    return out
