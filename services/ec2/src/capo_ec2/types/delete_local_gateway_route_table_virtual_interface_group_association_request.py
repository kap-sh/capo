"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.local_gateway_route_table_virtual_interface_group_association_id


class DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest(
    TypedDict, closed=True
):
    local_gateway_route_table_virtual_interface_group_association_id: NotRequired[
        "capo_ec2.types.local_gateway_route_table_virtual_interface_group_association_id.LocalGatewayRouteTableVirtualInterfaceGroupAssociationId"
    ]
    """<p> The ID of the local gateway route table virtual interface group association. </p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "local_gateway_route_table_virtual_interface_group_association_id" in value:
        pairs.append(
            (
                f"{key_prefix}LocalGatewayRouteTableVirtualInterfaceGroupAssociationId",
                str(
                    value[
                        "local_gateway_route_table_virtual_interface_group_association_id"
                    ]
                ),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
