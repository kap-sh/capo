"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayMulticastRegisteredGroupSources``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.value_string_list


class TransitGatewayMulticastRegisteredGroupSources(TypedDict, closed=True):
    transit_gateway_multicast_domain_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the transit gateway multicast domain.</p>"""
    registered_network_interface_ids: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The IDs of the network interfaces members registered with the transit gateway multicast group.</p>"""
    group_ip_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The IP address assigned to the transit gateway multicast group.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> TransitGatewayMulticastRegisteredGroupSources:
    out: TransitGatewayMulticastRegisteredGroupSources = {}  # type: ignore[typeddict-item]
    child_transit_gateway_multicast_domain_id = el.find(
        "transitGatewayMulticastDomainId"
    )
    if child_transit_gateway_multicast_domain_id is not None:
        out["transit_gateway_multicast_domain_id"] = str(
            child_transit_gateway_multicast_domain_id.text or ""
        )
    child_registered_network_interface_ids = el.find("registeredNetworkInterfaceIds")
    if child_registered_network_interface_ids is not None:
        import capo_ec2.types.value_string_list

        out["registered_network_interface_ids"] = (
            capo_ec2.types.value_string_list._deserialize_ec2_query(
                child_registered_network_interface_ids
            )
        )
    child_group_ip_address = el.find("groupIpAddress")
    if child_group_ip_address is not None:
        out["group_ip_address"] = str(child_group_ip_address.text or "")
    return out
