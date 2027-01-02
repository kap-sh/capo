"""Generated from Smithy shape ``com.amazonaws.route53#CreateReusableDelegationSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.nonce
    import capo_route_53.types.resource_id


class CreateReusableDelegationSetRequest(TypedDict, closed=True):
    caller_reference: "capo_route_53.types.nonce.Nonce"
    """<p>A unique string that identifies the request, and that allows you to retry failed <code>CreateReusableDelegationSet</code> requests without the risk of executing the operation twice. You must use a unique <code>CallerReference</code> string every time you submit a <code>CreateReusableDelegationSet</code> request. <code>CallerReference</code> can be any unique string, for example a date/time stamp.</p>"""
    hosted_zone_id: NotRequired["capo_route_53.types.resource_id.ResourceId"]
    """<p>If you want to mark the delegation set for an existing hosted zone as reusable, the ID for that hosted zone.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateReusableDelegationSetRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "CallerReference").text = str(value["caller_reference"])
    if "hosted_zone_id" in value:
        SubElement(el, "HostedZoneId").text = str(value["hosted_zone_id"])
