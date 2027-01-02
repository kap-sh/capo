"""Generated from Smithy shape ``com.amazonaws.networkmanager#RoutingInformationNextHop``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.external_region_code
    import capo_networkmanager.types.ip_address


class RoutingInformationNextHop(TypedDict, closed=True):
    ip_address: NotRequired["capo_networkmanager.types.ip_address.IPAddress"]
    """<p>The IP address of the next hop.</p>"""
    core_network_attachment_id: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The ID of the core network attachment for the next hop.</p>"""
    resource_id: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The ID of the resource for the next hop.</p>"""
    resource_type: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The type of resource for the next hop.</p>"""
    segment_name: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The name of the segment for the next hop.</p>"""
    edge_location: NotRequired[
        "capo_networkmanager.types.external_region_code.ExternalRegionCode"
    ]
    """<p>The edge location for the next hop.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RoutingInformationNextHop:
    out: RoutingInformationNextHop = {}  # type: ignore[typeddict-item]
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    if data.get("CoreNetworkAttachmentId") is not None:
        out["core_network_attachment_id"] = data["CoreNetworkAttachmentId"]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("SegmentName") is not None:
        out["segment_name"] = data["SegmentName"]
    if data.get("EdgeLocation") is not None:
        out["edge_location"] = data["EdgeLocation"]
    return out
