"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#VehicleStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.campaign_name
    import capo_iotfleetwise.types.vehicle_name
    import capo_iotfleetwise.types.vehicle_state


class VehicleStatus(TypedDict, closed=True):
    campaign_name: NotRequired["capo_iotfleetwise.types.campaign_name.campaignName"]
    """<p>The name of a campaign.</p>"""
    vehicle_name: NotRequired["capo_iotfleetwise.types.vehicle_name.vehicleName"]
    """<p>The unique ID of the vehicle.</p>"""
    status: NotRequired["capo_iotfleetwise.types.vehicle_state.VehicleState"]
    """<p>The status of a campaign, which can be one of the following:</p> <ul> <li> <p> <code>CREATED</code> - The campaign exists but is not yet approved.</p> </li> <li> <p> <code>READY</code> - The campaign is approved but has not been deployed to the vehicle. Data has not arrived at the vehicle yet.</p> </li> <li> <p> <code>HEALTHY</code> - The campaign is deployed to the vehicle.</p> </li> <li> <p> <code>SUSPENDED</code> - The campaign is suspended and data collection is paused.</p> </li> <li> <p> <code>DELETING</code> - The campaign is being removed from the vehicle.</p> </li> <li> <p> <code>READY_FOR_CHECKIN</code> - The campaign is approved and waiting for vehicle check-in before deployment.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> VehicleStatus:
    out: VehicleStatus = {}  # type: ignore[typeddict-item]
    if data.get("campaignName") is not None:
        out["campaign_name"] = data["campaignName"]
    if data.get("vehicleName") is not None:
        out["vehicle_name"] = data["vehicleName"]
    if data.get("status") is not None:
        import capo_iotfleetwise.types.vehicle_state

        out["status"] = capo_iotfleetwise.types.vehicle_state._deserialize_aws_json_1_0(
            data["status"]
        )
    return out
