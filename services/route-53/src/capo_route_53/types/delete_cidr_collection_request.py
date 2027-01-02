"""Generated from Smithy shape ``com.amazonaws.route53#DeleteCidrCollectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.uuid


class DeleteCidrCollectionRequest(TypedDict, closed=True):
    id: "capo_route_53.types.uuid.UUID"
    """<p>The UUID of the collection to delete.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: DeleteCidrCollectionRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
