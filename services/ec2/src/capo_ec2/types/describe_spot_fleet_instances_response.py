"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeSpotFleetInstancesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.active_instance_set
    import capo_ec2.types.string


class DescribeSpotFleetInstancesResponse(TypedDict, closed=True):
    active_instances: NotRequired[
        "capo_ec2.types.active_instance_set.ActiveInstanceSet"
    ]
    """<p>The running instances. This list is refreshed periodically and might be out of date.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""
    spot_fleet_request_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Spot Fleet request.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeSpotFleetInstancesResponse:
    out: DescribeSpotFleetInstancesResponse = {}  # type: ignore[typeddict-item]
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
    child_spot_fleet_request_id = el.find("spotFleetRequestId")
    if child_spot_fleet_request_id is not None:
        out["spot_fleet_request_id"] = str(child_spot_fleet_request_id.text or "")
    return out
