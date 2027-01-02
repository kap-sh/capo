"""Generated from Smithy shape ``com.amazonaws.ec2#SearchTransitGatewayMulticastGroupsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_multicast_group_list


class SearchTransitGatewayMulticastGroupsResult(TypedDict, closed=True):
    multicast_groups: NotRequired[
        "capo_ec2.types.transit_gateway_multicast_group_list.TransitGatewayMulticastGroupList"
    ]
    """<p>Information about the transit gateway multicast group.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SearchTransitGatewayMulticastGroupsResult:
    out: SearchTransitGatewayMulticastGroupsResult = {}  # type: ignore[typeddict-item]
    child_multicast_groups = el.find("multicastGroups")
    if child_multicast_groups is not None:
        import capo_ec2.types.transit_gateway_multicast_group_list

        out["multicast_groups"] = (
            capo_ec2.types.transit_gateway_multicast_group_list._deserialize_ec2_query(
                child_multicast_groups
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
