"""Generated from Smithy shape ``com.amazonaws.route53#ChangeResourceRecordSetsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.change_batch
    import capo_route_53.types.resource_id


class ChangeResourceRecordSetsRequest(TypedDict, closed=True):
    hosted_zone_id: "capo_route_53.types.resource_id.ResourceId"
    """<p>The ID of the hosted zone that contains the resource record sets that you want to change.</p>"""
    change_batch: "capo_route_53.types.change_batch.ChangeBatch"
    """<p>A complex type that contains an optional comment and the <code>Changes</code> element.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: ChangeResourceRecordSetsRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_route_53.types.change_batch

    capo_route_53.types.change_batch._serialize_xml(
        value["change_batch"], el, "ChangeBatch"
    )
