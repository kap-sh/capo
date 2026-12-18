"""Generated from Smithy shape ``com.amazonaws.route53#ListCidrLocationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.pagination_token
    import capo_route_53.types.uuid


class ListCidrLocationsRequest(TypedDict, closed=True):
    collection_id: "capo_route_53.types.uuid.UUID"
    """<p>The CIDR collection ID.</p>"""
    next_token: NotRequired["capo_route_53.types.pagination_token.PaginationToken"]
    """<p>An opaque pagination token to indicate where the service is to begin enumerating results.</p> <p>If no value is provided, the listing of results starts from the beginning.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of CIDR collection locations to return in the response.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: ListCidrLocationsRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> ListCidrLocationsRequest:
    out: ListCidrLocationsRequest = {}  # type: ignore[typeddict-item]
    child_collection_id = el.find("CollectionId")
    if child_collection_id is not None:
        out["collection_id"] = str(child_collection_id.text or "")
    else:
        out["collection_id"] = ""
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_max_results = el.find("MaxResults")
    if child_max_results is not None:
        out["max_results"] = int(child_max_results.text or "")
    return out
