"""Generated from Smithy shape ``com.amazonaws.ec2#ServiceLinkVirtualInterface``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.long
    import capo_ec2.types.outpost_lag_id
    import capo_ec2.types.resource_arn
    import capo_ec2.types.service_link_virtual_interface_configuration_state
    import capo_ec2.types.service_link_virtual_interface_id
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class ServiceLinkVirtualInterface(TypedDict, closed=True):
    service_link_virtual_interface_id: NotRequired[
        "capo_ec2.types.service_link_virtual_interface_id.ServiceLinkVirtualInterfaceId"
    ]
    """<p>The ID of the service link virtual interface.</p>"""
    service_link_virtual_interface_arn: NotRequired[
        "capo_ec2.types.resource_arn.ResourceArn"
    ]
    """<p>The Amazon Resource Number (ARN) for the service link virtual interface. </p>"""
    outpost_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The Outpost ID for the service link virtual interface.</p>"""
    outpost_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Outpost Amazon Resource Number (ARN) for the service link virtual interface.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the service link virtual interface..</p>"""
    local_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 address assigned to the local gateway virtual interface on the Outpost side.</p>"""
    peer_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 peer address for the service link virtual interface.</p>"""
    peer_bgp_asn: NotRequired["capo_ec2.types.long.Long"]
    """<p>The ASN for the Border Gateway Protocol (BGP) associated with the service link virtual interface.</p>"""
    vlan: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The virtual local area network for the service link virtual interface.</p>"""
    outpost_lag_id: NotRequired["capo_ec2.types.outpost_lag_id.OutpostLagId"]
    """<p>The link aggregation group (LAG) ID for the service link virtual interface.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags associated with the service link virtual interface.</p>"""
    configuration_state: NotRequired[
        "capo_ec2.types.service_link_virtual_interface_configuration_state.ServiceLinkVirtualInterfaceConfigurationState"
    ]
    """<p>The current state of the service link virtual interface.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ServiceLinkVirtualInterface:
    out: ServiceLinkVirtualInterface = {}  # type: ignore[typeddict-item]
    child_service_link_virtual_interface_id = el.find("serviceLinkVirtualInterfaceId")
    if child_service_link_virtual_interface_id is not None:
        out["service_link_virtual_interface_id"] = str(
            child_service_link_virtual_interface_id.text or ""
        )
    child_service_link_virtual_interface_arn = el.find("serviceLinkVirtualInterfaceArn")
    if child_service_link_virtual_interface_arn is not None:
        out["service_link_virtual_interface_arn"] = str(
            child_service_link_virtual_interface_arn.text or ""
        )
    child_outpost_id = el.find("outpostId")
    if child_outpost_id is not None:
        out["outpost_id"] = str(child_outpost_id.text or "")
    child_outpost_arn = el.find("outpostArn")
    if child_outpost_arn is not None:
        out["outpost_arn"] = str(child_outpost_arn.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_local_address = el.find("localAddress")
    if child_local_address is not None:
        out["local_address"] = str(child_local_address.text or "")
    child_peer_address = el.find("peerAddress")
    if child_peer_address is not None:
        out["peer_address"] = str(child_peer_address.text or "")
    child_peer_bgp_asn = el.find("peerBgpAsn")
    if child_peer_bgp_asn is not None:
        out["peer_bgp_asn"] = int(child_peer_bgp_asn.text or "")
    child_vlan = el.find("vlan")
    if child_vlan is not None:
        out["vlan"] = int(child_vlan.text or "")
    child_outpost_lag_id = el.find("outpostLagId")
    if child_outpost_lag_id is not None:
        out["outpost_lag_id"] = str(child_outpost_lag_id.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_configuration_state = el.find("configurationState")
    if child_configuration_state is not None:
        import capo_ec2.types.service_link_virtual_interface_configuration_state

        out["configuration_state"] = (
            capo_ec2.types.service_link_virtual_interface_configuration_state._deserialize_ec2_query(
                child_configuration_state
            )
        )
    return out
