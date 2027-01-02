"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DeleteOmniDashboardInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.dashboard_id
    import capo_cloudwatchomni.types.space_id


class DeleteOmniDashboardInput(TypedDict, closed=True):
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The unique ID of the space."""
    dashboard_id: "capo_cloudwatchomni.types.dashboard_id.DashboardId"
    """The unique ID of the dashboard."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteOmniDashboardInput) -> dict:
    out: dict = {}
    out["spaceId"] = value["space_id"]
    out["dashboardId"] = value["dashboard_id"]
    return out
