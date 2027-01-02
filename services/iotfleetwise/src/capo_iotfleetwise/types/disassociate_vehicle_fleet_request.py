"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#DisassociateVehicleFleetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.fleet_id
    import capo_iotfleetwise.types.vehicle_name


class DisassociateVehicleFleetRequest(TypedDict, closed=True):
    vehicle_name: "capo_iotfleetwise.types.vehicle_name.vehicleName"
    """<p> The unique ID of the vehicle to disassociate from the fleet.</p>"""
    fleet_id: "capo_iotfleetwise.types.fleet_id.fleetId"
    """<p> The unique ID of a fleet. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DisassociateVehicleFleetRequest) -> dict:
    out: dict = {}
    out["vehicleName"] = value["vehicle_name"]
    out["fleetId"] = value["fleet_id"]
    return out
