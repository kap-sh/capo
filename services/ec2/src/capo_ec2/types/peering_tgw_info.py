"""Generated from Smithy shape ``com.amazonaws.ec2#PeeringTgwInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class PeeringTgwInfo(TypedDict, closed=True):
    transit_gateway_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the transit gateway.</p>"""
    core_network_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the core network where the transit gateway peer is located.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the transit gateway.</p>"""
    region: NotRequired["capo_ec2.types.string.String"]
    """<p>The Region of the transit gateway.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PeeringTgwInfo:
    out: PeeringTgwInfo = {}  # type: ignore[typeddict-item]
    child_transit_gateway_id = el.find("transitGatewayId")
    if child_transit_gateway_id is not None:
        out["transit_gateway_id"] = str(child_transit_gateway_id.text or "")
    child_core_network_id = el.find("coreNetworkId")
    if child_core_network_id is not None:
        out["core_network_id"] = str(child_core_network_id.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_region = el.find("region")
    if child_region is not None:
        out["region"] = str(child_region.text or "")
    return out
