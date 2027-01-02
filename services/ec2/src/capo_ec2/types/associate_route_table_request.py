"""Generated from Smithy shape ``com.amazonaws.ec2#AssociateRouteTableRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.ipv4_pool_ec2_id
    import capo_ec2.types.route_gateway_id
    import capo_ec2.types.route_table_id
    import capo_ec2.types.subnet_id


class AssociateRouteTableRequest(TypedDict, closed=True):
    gateway_id: NotRequired["capo_ec2.types.route_gateway_id.RouteGatewayId"]
    """<p>The ID of the internet gateway or virtual private gateway.</p>"""
    public_ipv4_pool: NotRequired["capo_ec2.types.ipv4_pool_ec2_id.Ipv4PoolEc2Id"]
    """<p>The ID of a public IPv4 pool. A public IPv4 pool is a pool of IPv4 addresses that you've brought to Amazon Web Services with BYOIP.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    subnet_id: NotRequired["capo_ec2.types.subnet_id.SubnetId"]
    """<p>The ID of the subnet.</p>"""
    route_table_id: NotRequired["capo_ec2.types.route_table_id.RouteTableId"]
    """<p>The ID of the route table.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AssociateRouteTableRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "gateway_id" in value:
        pairs.append((f"{key_prefix}GatewayId", str(value["gateway_id"])))
    if "public_ipv4_pool" in value:
        pairs.append((f"{key_prefix}PublicIpv4Pool", str(value["public_ipv4_pool"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "subnet_id" in value:
        pairs.append((f"{key_prefix}SubnetId", str(value["subnet_id"])))
    if "route_table_id" in value:
        pairs.append((f"{key_prefix}RouteTableId", str(value["route_table_id"])))
