"""Generated from Smithy shape ``com.amazonaws.ec2#CreateFleetResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.create_fleet_errors_set
    import capo_ec2.types.create_fleet_instances_set
    import capo_ec2.types.fleet_id


class CreateFleetResult(TypedDict, closed=True):
    fleet_id: NotRequired["capo_ec2.types.fleet_id.FleetId"]
    """<p>The ID of the EC2 Fleet.</p>"""
    errors: NotRequired["capo_ec2.types.create_fleet_errors_set.CreateFleetErrorsSet"]
    """<p>Information about the instances that could not be launched by the fleet. Supported only for fleets of type <code>instant</code>.</p>"""
    instances: NotRequired[
        "capo_ec2.types.create_fleet_instances_set.CreateFleetInstancesSet"
    ]
    """<p>Information about the instances that were launched by the fleet. Supported only for fleets of type <code>instant</code>.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateFleetResult:
    out: CreateFleetResult = {}  # type: ignore[typeddict-item]
    child_fleet_id = el.find("fleetId")
    if child_fleet_id is not None:
        out["fleet_id"] = str(child_fleet_id.text or "")
    child_errors = el.find("errorSet")
    if child_errors is not None:
        import capo_ec2.types.create_fleet_errors_set

        out["errors"] = capo_ec2.types.create_fleet_errors_set._deserialize_ec2_query(
            child_errors
        )
    child_instances = el.find("fleetInstanceSet")
    if child_instances is not None:
        import capo_ec2.types.create_fleet_instances_set

        out["instances"] = (
            capo_ec2.types.create_fleet_instances_set._deserialize_ec2_query(
                child_instances
            )
        )
    return out
