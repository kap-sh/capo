"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVpcPeeringConnectionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.vpc_peering_connection_list


class DescribeVpcPeeringConnectionsResult(TypedDict, closed=True):
    vpc_peering_connections: NotRequired[
        "capo_ec2.types.vpc_peering_connection_list.VpcPeeringConnectionList"
    ]
    """<p>Information about the VPC peering connections.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeVpcPeeringConnectionsResult:
    out: DescribeVpcPeeringConnectionsResult = {}  # type: ignore[typeddict-item]
    child_vpc_peering_connections = el.find("vpcPeeringConnectionSet")
    if child_vpc_peering_connections is not None:
        import capo_ec2.types.vpc_peering_connection_list

        out["vpc_peering_connections"] = (
            capo_ec2.types.vpc_peering_connection_list._deserialize_ec2_query(
                child_vpc_peering_connections
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
