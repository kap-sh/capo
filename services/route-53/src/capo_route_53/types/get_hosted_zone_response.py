"""Generated from Smithy shape ``com.amazonaws.route53#GetHostedZoneResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element
from capo_route_53.errors import DeserializationError

if TYPE_CHECKING:
    import capo_route_53.types.delegation_set
    import capo_route_53.types.hosted_zone
    import capo_route_53.types.vp_cs


class GetHostedZoneResponse(TypedDict, closed=True):
    hosted_zone: "capo_route_53.types.hosted_zone.HostedZone"
    """<p>A complex type that contains general information about the specified hosted zone.</p>"""
    delegation_set: NotRequired["capo_route_53.types.delegation_set.DelegationSet"]
    """<p>A complex type that lists the Amazon Route 53 name servers for the specified hosted zone.</p>"""
    vp_cs: NotRequired["capo_route_53.types.vp_cs.VPCs"]
    """<p>A complex type that contains information about the VPCs that are associated with the specified hosted zone.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetHostedZoneResponse:
    out: GetHostedZoneResponse = {}  # type: ignore[typeddict-item]
    child_hosted_zone = el.find("HostedZone")
    if child_hosted_zone is not None:
        import capo_route_53.types.hosted_zone

        out["hosted_zone"] = capo_route_53.types.hosted_zone._deserialize_xml(
            child_hosted_zone
        )
    else:
        raise DeserializationError("GetHostedZoneResponse.hosted_zone required")
    child_delegation_set = el.find("DelegationSet")
    if child_delegation_set is not None:
        import capo_route_53.types.delegation_set

        out["delegation_set"] = capo_route_53.types.delegation_set._deserialize_xml(
            child_delegation_set
        )
    child_vp_cs = el.find("VPCs")
    if child_vp_cs is not None:
        import capo_route_53.types.vp_cs

        out["vp_cs"] = capo_route_53.types.vp_cs._deserialize_xml(child_vp_cs)
    return out
