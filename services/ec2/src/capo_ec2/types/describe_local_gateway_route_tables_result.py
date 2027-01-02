"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeLocalGatewayRouteTablesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.local_gateway_route_table_set
    import capo_ec2.types.string


class DescribeLocalGatewayRouteTablesResult(TypedDict, closed=True):
    local_gateway_route_tables: NotRequired[
        "capo_ec2.types.local_gateway_route_table_set.LocalGatewayRouteTableSet"
    ]
    """<p>Information about the local gateway route tables.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeLocalGatewayRouteTablesResult:
    out: DescribeLocalGatewayRouteTablesResult = {}  # type: ignore[typeddict-item]
    child_local_gateway_route_tables = el.find("localGatewayRouteTableSet")
    if child_local_gateway_route_tables is not None:
        import capo_ec2.types.local_gateway_route_table_set

        out["local_gateway_route_tables"] = (
            capo_ec2.types.local_gateway_route_table_set._deserialize_ec2_query(
                child_local_gateway_route_tables
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
