"""Generated from Smithy shape ``com.amazonaws.deadline#AssumeFleetRoleForWorkerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.fleet_id
    import capo_deadline.types.worker_id


class AssumeFleetRoleForWorkerRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID for the fleet's farm."""
    fleet_id: "capo_deadline.types.fleet_id.FleetId"
    """The fleet ID that contains the worker."""
    worker_id: "capo_deadline.types.worker_id.WorkerId"
    """The ID of the worker assuming the fleet role."""


# --- restJson1 ser/de ---
def serialize_json(value: AssumeFleetRoleForWorkerRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> AssumeFleetRoleForWorkerRequest:
    out: AssumeFleetRoleForWorkerRequest = {}  # type: ignore[typeddict-item]
    if data.get("farmId") is not None:
        out["farm_id"] = data["farmId"]
    else:
        out["farm_id"] = ""
    if data.get("fleetId") is not None:
        out["fleet_id"] = data["fleetId"]
    else:
        out["fleet_id"] = ""
    if data.get("workerId") is not None:
        out["worker_id"] = data["workerId"]
    else:
        out["worker_id"] = ""
    return out
