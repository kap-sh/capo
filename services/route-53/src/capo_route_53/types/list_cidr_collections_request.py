"""Generated from Smithy shape ``com.amazonaws.route53#ListCidrCollectionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.pagination_token


class ListCidrCollectionsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_route_53.types.pagination_token.PaginationToken"]
    """<p>An opaque pagination token to indicate where the service is to begin enumerating results.</p> <p>If no value is provided, the listing of results starts from the beginning.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of CIDR collections to return in the response.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: ListCidrCollectionsRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
