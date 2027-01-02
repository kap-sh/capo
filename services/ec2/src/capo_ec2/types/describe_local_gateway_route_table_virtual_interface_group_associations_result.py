"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.local_gateway_route_table_virtual_interface_group_association_set
    import capo_ec2.types.string


class DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsResult(
    TypedDict, closed=True
):
    local_gateway_route_table_virtual_interface_group_associations: NotRequired[
        "capo_ec2.types.local_gateway_route_table_virtual_interface_group_association_set.LocalGatewayRouteTableVirtualInterfaceGroupAssociationSet"
    ]
    """<p>Information about the associations.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsResult:
    out: DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsResult = {}  # type: ignore[typeddict-item]
    child_local_gateway_route_table_virtual_interface_group_associations = el.find(
        "localGatewayRouteTableVirtualInterfaceGroupAssociationSet"
    )
    if child_local_gateway_route_table_virtual_interface_group_associations is not None:
        import capo_ec2.types.local_gateway_route_table_virtual_interface_group_association_set

        out["local_gateway_route_table_virtual_interface_group_associations"] = (
            capo_ec2.types.local_gateway_route_table_virtual_interface_group_association_set._deserialize_ec2_query(
                child_local_gateway_route_table_virtual_interface_group_associations
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
