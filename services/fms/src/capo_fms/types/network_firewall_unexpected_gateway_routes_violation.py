"""Generated from Smithy shape ``com.amazonaws.fms#NetworkFirewallUnexpectedGatewayRoutesViolation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.resource_id
    import capo_fms.types.routes


class NetworkFirewallUnexpectedGatewayRoutesViolation(TypedDict, closed=True):
    gateway_id: NotRequired["capo_fms.types.resource_id.ResourceId"]
    """<p>Information about the gateway ID.</p>"""
    violating_routes: NotRequired["capo_fms.types.routes.Routes"]
    """<p>The routes that are in violation.</p>"""
    route_table_id: NotRequired["capo_fms.types.resource_id.ResourceId"]
    """<p>Information about the route table.</p>"""
    vpc_id: NotRequired["capo_fms.types.resource_id.ResourceId"]
    """<p>Information about the VPC ID.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> NetworkFirewallUnexpectedGatewayRoutesViolation:
    out: NetworkFirewallUnexpectedGatewayRoutesViolation = {}  # type: ignore[typeddict-item]
    if data.get("GatewayId") is not None:
        out["gateway_id"] = data["GatewayId"]
    if data.get("ViolatingRoutes") is not None:
        import capo_fms.types.routes

        out["violating_routes"] = capo_fms.types.routes._deserialize_aws_json_1_1(
            data["ViolatingRoutes"]
        )
    if data.get("RouteTableId") is not None:
        out["route_table_id"] = data["RouteTableId"]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> NetworkFirewallUnexpectedGatewayRoutesViolation:
    out: NetworkFirewallUnexpectedGatewayRoutesViolation = {}  # type: ignore[typeddict-item]
    if data.get("GatewayId") is not None:
        out["gateway_id"] = data["GatewayId"]
    if data.get("ViolatingRoutes") is not None:
        import capo_fms.types.routes

        out["violating_routes"] = capo_fms.types.routes._deserialize_cbor(
            data["ViolatingRoutes"]
        )
    if data.get("RouteTableId") is not None:
        out["route_table_id"] = data["RouteTableId"]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    return out
