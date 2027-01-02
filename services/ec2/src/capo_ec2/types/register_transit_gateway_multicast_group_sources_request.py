"""Generated from Smithy shape ``com.amazonaws.ec2#RegisterTransitGatewayMulticastGroupSourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_multicast_domain_id
    import capo_ec2.types.transit_gateway_network_interface_id_list


class RegisterTransitGatewayMulticastGroupSourcesRequest(TypedDict, closed=True):
    transit_gateway_multicast_domain_id: NotRequired[
        "capo_ec2.types.transit_gateway_multicast_domain_id.TransitGatewayMulticastDomainId"
    ]
    """<p>The ID of the transit gateway multicast domain.</p>"""
    group_ip_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The IP address assigned to the transit gateway multicast group.</p>"""
    network_interface_ids: NotRequired[
        "capo_ec2.types.transit_gateway_network_interface_id_list.TransitGatewayNetworkInterfaceIdList"
    ]
    """<p>The group sources' network interface IDs to register with the transit gateway multicast group.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RegisterTransitGatewayMulticastGroupSourcesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "transit_gateway_multicast_domain_id" in value:
        pairs.append(
            (
                f"{key_prefix}TransitGatewayMulticastDomainId",
                str(value["transit_gateway_multicast_domain_id"]),
            )
        )
    if "group_ip_address" in value:
        pairs.append((f"{key_prefix}GroupIpAddress", str(value["group_ip_address"])))
    if "network_interface_ids" in value:
        import capo_ec2.types.transit_gateway_network_interface_id_list

        capo_ec2.types.transit_gateway_network_interface_id_list._serialize_ec2_query(
            value["network_interface_ids"], pairs, f"{key_prefix}NetworkInterfaceIds"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
