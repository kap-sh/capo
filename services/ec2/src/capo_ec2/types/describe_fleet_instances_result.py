"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeFleetInstancesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.active_instance_set
    import capo_ec2.types.fleet_id
    import capo_ec2.types.string


class DescribeFleetInstancesResult(TypedDict, closed=True):
    active_instances: NotRequired[
        "capo_ec2.types.active_instance_set.ActiveInstanceSet"
    ]
    """<p>The running instances. This list is refreshed periodically and might be out of date.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""
    fleet_id: NotRequired["capo_ec2.types.fleet_id.FleetId"]
    """<p>The ID of the EC2 Fleet.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeFleetInstancesResult:
    out: DescribeFleetInstancesResult = {}  # type: ignore[typeddict-item]
    child_active_instances = el.find("activeInstanceSet")
    if child_active_instances is not None:
        import capo_ec2.types.active_instance_set

        out["active_instances"] = (
            capo_ec2.types.active_instance_set._deserialize_ec2_query(
                child_active_instances
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_fleet_id = el.find("fleetId")
    if child_fleet_id is not None:
        out["fleet_id"] = str(child_fleet_id.text or "")
    return out
