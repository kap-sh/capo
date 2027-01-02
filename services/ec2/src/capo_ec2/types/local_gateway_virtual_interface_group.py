"""Generated from Smithy shape ``com.amazonaws.ec2#LocalGatewayVirtualInterfaceGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.local_gateway_virtual_interface_group_configuration_state
    import capo_ec2.types.local_gateway_virtual_interface_group_id
    import capo_ec2.types.local_gateway_virtual_interface_id_set
    import capo_ec2.types.long
    import capo_ec2.types.resource_arn
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class LocalGatewayVirtualInterfaceGroup(TypedDict, closed=True):
    local_gateway_virtual_interface_group_id: NotRequired[
        "capo_ec2.types.local_gateway_virtual_interface_group_id.LocalGatewayVirtualInterfaceGroupId"
    ]
    """<p>The ID of the virtual interface group.</p>"""
    local_gateway_virtual_interface_ids: NotRequired[
        "capo_ec2.types.local_gateway_virtual_interface_id_set.LocalGatewayVirtualInterfaceIdSet"
    ]
    """<p>The IDs of the virtual interfaces.</p>"""
    local_gateway_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the local gateway.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the local gateway virtual interface group.</p>"""
    local_bgp_asn: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The Autonomous System Number(ASN) for the local Border Gateway Protocol (BGP).</p>"""
    local_bgp_asn_extended: NotRequired["capo_ec2.types.long.Long"]
    """<p>The extended 32-bit ASN for the local BGP configuration.</p>"""
    local_gateway_virtual_interface_group_arn: NotRequired[
        "capo_ec2.types.resource_arn.ResourceArn"
    ]
    """<p>The Amazon Resource Number (ARN) of the local gateway virtual interface group.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the virtual interface group.</p>"""
    configuration_state: NotRequired[
        "capo_ec2.types.local_gateway_virtual_interface_group_configuration_state.LocalGatewayVirtualInterfaceGroupConfigurationState"
    ]
    """<p>The current state of the local gateway virtual interface group.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> LocalGatewayVirtualInterfaceGroup:
    out: LocalGatewayVirtualInterfaceGroup = {}  # type: ignore[typeddict-item]
    child_local_gateway_virtual_interface_group_id = el.find(
        "localGatewayVirtualInterfaceGroupId"
    )
    if child_local_gateway_virtual_interface_group_id is not None:
        out["local_gateway_virtual_interface_group_id"] = str(
            child_local_gateway_virtual_interface_group_id.text or ""
        )
    child_local_gateway_virtual_interface_ids = el.find(
        "localGatewayVirtualInterfaceIdSet"
    )
    if child_local_gateway_virtual_interface_ids is not None:
        import capo_ec2.types.local_gateway_virtual_interface_id_set

        out["local_gateway_virtual_interface_ids"] = (
            capo_ec2.types.local_gateway_virtual_interface_id_set._deserialize_ec2_query(
                child_local_gateway_virtual_interface_ids
            )
        )
    child_local_gateway_id = el.find("localGatewayId")
    if child_local_gateway_id is not None:
        out["local_gateway_id"] = str(child_local_gateway_id.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_local_bgp_asn = el.find("localBgpAsn")
    if child_local_bgp_asn is not None:
        out["local_bgp_asn"] = int(child_local_bgp_asn.text or "")
    child_local_bgp_asn_extended = el.find("localBgpAsnExtended")
    if child_local_bgp_asn_extended is not None:
        out["local_bgp_asn_extended"] = int(child_local_bgp_asn_extended.text or "")
    child_local_gateway_virtual_interface_group_arn = el.find(
        "localGatewayVirtualInterfaceGroupArn"
    )
    if child_local_gateway_virtual_interface_group_arn is not None:
        out["local_gateway_virtual_interface_group_arn"] = str(
            child_local_gateway_virtual_interface_group_arn.text or ""
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_configuration_state = el.find("configurationState")
    if child_configuration_state is not None:
        import capo_ec2.types.local_gateway_virtual_interface_group_configuration_state

        out["configuration_state"] = (
            capo_ec2.types.local_gateway_virtual_interface_group_configuration_state._deserialize_ec2_query(
                child_configuration_state
            )
        )
    return out
