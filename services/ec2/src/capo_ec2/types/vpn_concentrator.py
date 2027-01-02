"""Generated from Smithy shape ``com.amazonaws.ec2#VpnConcentrator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class VpnConcentrator(TypedDict, closed=True):
    vpn_concentrator_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the VPN concentrator.</p>"""
    state: NotRequired["capo_ec2.types.string.String"]
    """<p>The current state of the VPN concentrator.</p>"""
    transit_gateway_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the transit gateway associated with the VPN concentrator.</p>"""
    transit_gateway_attachment_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the transit gateway attachment for the VPN concentrator.</p>"""
    type: NotRequired["capo_ec2.types.string.String"]
    """<p>The type of VPN concentrator.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Any tags assigned to the VPN concentrator.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpnConcentrator:
    out: VpnConcentrator = {}  # type: ignore[typeddict-item]
    child_vpn_concentrator_id = el.find("vpnConcentratorId")
    if child_vpn_concentrator_id is not None:
        out["vpn_concentrator_id"] = str(child_vpn_concentrator_id.text or "")
    child_state = el.find("state")
    if child_state is not None:
        out["state"] = str(child_state.text or "")
    child_transit_gateway_id = el.find("transitGatewayId")
    if child_transit_gateway_id is not None:
        out["transit_gateway_id"] = str(child_transit_gateway_id.text or "")
    child_transit_gateway_attachment_id = el.find("transitGatewayAttachmentId")
    if child_transit_gateway_attachment_id is not None:
        out["transit_gateway_attachment_id"] = str(
            child_transit_gateway_attachment_id.text or ""
        )
    child_type = el.find("type")
    if child_type is not None:
        out["type"] = str(child_type.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
