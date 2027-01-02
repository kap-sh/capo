"""Generated from Smithy shape ``com.amazonaws.ec2#GetVpnTunnelReplacementStatusResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.customer_gateway_id
    import capo_ec2.types.maintenance_details
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_id
    import capo_ec2.types.vpn_connection_id
    import capo_ec2.types.vpn_gateway_id


class GetVpnTunnelReplacementStatusResult(TypedDict, closed=True):
    vpn_connection_id: NotRequired["capo_ec2.types.vpn_connection_id.VpnConnectionId"]
    """<p>The ID of the Site-to-Site VPN connection. </p>"""
    transit_gateway_id: NotRequired[
        "capo_ec2.types.transit_gateway_id.TransitGatewayId"
    ]
    """<p>The ID of the transit gateway associated with the VPN connection.</p>"""
    customer_gateway_id: NotRequired[
        "capo_ec2.types.customer_gateway_id.CustomerGatewayId"
    ]
    """<p>The ID of the customer gateway.</p>"""
    vpn_gateway_id: NotRequired["capo_ec2.types.vpn_gateway_id.VpnGatewayId"]
    """<p>The ID of the virtual private gateway.</p>"""
    vpn_tunnel_outside_ip_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The external IP address of the VPN tunnel.</p>"""
    maintenance_details: NotRequired[
        "capo_ec2.types.maintenance_details.MaintenanceDetails"
    ]
    """<p>Get details of pending tunnel endpoint maintenance.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetVpnTunnelReplacementStatusResult:
    out: GetVpnTunnelReplacementStatusResult = {}  # type: ignore[typeddict-item]
    child_vpn_connection_id = el.find("vpnConnectionId")
    if child_vpn_connection_id is not None:
        out["vpn_connection_id"] = str(child_vpn_connection_id.text or "")
    child_transit_gateway_id = el.find("transitGatewayId")
    if child_transit_gateway_id is not None:
        out["transit_gateway_id"] = str(child_transit_gateway_id.text or "")
    child_customer_gateway_id = el.find("customerGatewayId")
    if child_customer_gateway_id is not None:
        out["customer_gateway_id"] = str(child_customer_gateway_id.text or "")
    child_vpn_gateway_id = el.find("vpnGatewayId")
    if child_vpn_gateway_id is not None:
        out["vpn_gateway_id"] = str(child_vpn_gateway_id.text or "")
    child_vpn_tunnel_outside_ip_address = el.find("vpnTunnelOutsideIpAddress")
    if child_vpn_tunnel_outside_ip_address is not None:
        out["vpn_tunnel_outside_ip_address"] = str(
            child_vpn_tunnel_outside_ip_address.text or ""
        )
    child_maintenance_details = el.find("maintenanceDetails")
    if child_maintenance_details is not None:
        import capo_ec2.types.maintenance_details

        out["maintenance_details"] = (
            capo_ec2.types.maintenance_details._deserialize_ec2_query(
                child_maintenance_details
            )
        )
    return out
