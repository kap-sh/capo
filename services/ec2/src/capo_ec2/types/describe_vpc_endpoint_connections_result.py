"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVpcEndpointConnectionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.vpc_endpoint_connection_set


class DescribeVpcEndpointConnectionsResult(TypedDict, closed=True):
    vpc_endpoint_connections: NotRequired[
        "capo_ec2.types.vpc_endpoint_connection_set.VpcEndpointConnectionSet"
    ]
    """<p>Information about the VPC endpoint connections.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeVpcEndpointConnectionsResult:
    out: DescribeVpcEndpointConnectionsResult = {}  # type: ignore[typeddict-item]
    child_vpc_endpoint_connections = el.find("vpcEndpointConnectionSet")
    if child_vpc_endpoint_connections is not None:
        import capo_ec2.types.vpc_endpoint_connection_set

        out["vpc_endpoint_connections"] = (
            capo_ec2.types.vpc_endpoint_connection_set._deserialize_ec2_query(
                child_vpc_endpoint_connections
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
