"""Generated from Smithy shape ``com.amazonaws.route53#GetHostedZoneChangeBatchRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.resource_id


class GetHostedZoneChangeBatchRequest(TypedDict, closed=True):
    hosted_zone_id: "capo_route_53.types.resource_id.ResourceId"
    """<p>The ID of the hosted zone that contains the change batch.</p>"""
    change_id: "capo_route_53.types.resource_id.ResourceId"
    """<p>The ID of the change batch that you want to get. This is the ID that <code>ChangeResourceRecordSets</code> returns in <code>ChangeInfo/Id</code>. You can specify the ID with or without the <code>/change/</code> prefix.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: GetHostedZoneChangeBatchRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> GetHostedZoneChangeBatchRequest:
    out: GetHostedZoneChangeBatchRequest = {}  # type: ignore[typeddict-item]
    child_hosted_zone_id = el.find("HostedZoneId")
    if child_hosted_zone_id is not None:
        out["hosted_zone_id"] = str(child_hosted_zone_id.text or "")
    else:
        out["hosted_zone_id"] = ""
    child_change_id = el.find("ChangeId")
    if child_change_id is not None:
        out["change_id"] = str(child_change_id.text or "")
    else:
        out["change_id"] = ""
    return out
