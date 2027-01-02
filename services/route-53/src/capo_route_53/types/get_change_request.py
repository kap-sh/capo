"""Generated from Smithy shape ``com.amazonaws.route53#GetChangeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.change_id


class GetChangeRequest(TypedDict, closed=True):
    id: "capo_route_53.types.change_id.ChangeId"
    """<p>The ID of the change batch request. The value that you specify here is the value that <code>ChangeResourceRecordSets</code> returned in the <code>Id</code> element when you submitted the request.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: GetChangeRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)
