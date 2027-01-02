"""Generated from Smithy shape ``com.amazonaws.fms#NetworkFirewallUnexpectedFirewallRoutesViolation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.resource_id
    import capo_fms.types.routes


class NetworkFirewallUnexpectedFirewallRoutesViolation(TypedDict, closed=True):
    firewall_subnet_id: NotRequired["capo_fms.types.resource_id.ResourceId"]
    """<p>The subnet ID for the firewall.</p>"""
    violating_routes: NotRequired["capo_fms.types.routes.Routes"]
    """<p>The routes that are in violation.</p>"""
    route_table_id: NotRequired["capo_fms.types.resource_id.ResourceId"]
    """<p>The ID of the route table.</p>"""
    firewall_endpoint: NotRequired["capo_fms.types.resource_id.ResourceId"]
    """<p>The endpoint of the firewall.</p>"""
    vpc_id: NotRequired["capo_fms.types.resource_id.ResourceId"]
    """<p>Information about the VPC ID.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> NetworkFirewallUnexpectedFirewallRoutesViolation:
    out: NetworkFirewallUnexpectedFirewallRoutesViolation = {}  # type: ignore[typeddict-item]
    if data.get("FirewallSubnetId") is not None:
        out["firewall_subnet_id"] = data["FirewallSubnetId"]
    if data.get("ViolatingRoutes") is not None:
        import capo_fms.types.routes

        out["violating_routes"] = capo_fms.types.routes._deserialize_aws_json_1_1(
            data["ViolatingRoutes"]
        )
    if data.get("RouteTableId") is not None:
        out["route_table_id"] = data["RouteTableId"]
    if data.get("FirewallEndpoint") is not None:
        out["firewall_endpoint"] = data["FirewallEndpoint"]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> NetworkFirewallUnexpectedFirewallRoutesViolation:
    out: NetworkFirewallUnexpectedFirewallRoutesViolation = {}  # type: ignore[typeddict-item]
    if data.get("FirewallSubnetId") is not None:
        out["firewall_subnet_id"] = data["FirewallSubnetId"]
    if data.get("ViolatingRoutes") is not None:
        import capo_fms.types.routes

        out["violating_routes"] = capo_fms.types.routes._deserialize_cbor(
            data["ViolatingRoutes"]
        )
    if data.get("RouteTableId") is not None:
        out["route_table_id"] = data["RouteTableId"]
    if data.get("FirewallEndpoint") is not None:
        out["firewall_endpoint"] = data["FirewallEndpoint"]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    return out
