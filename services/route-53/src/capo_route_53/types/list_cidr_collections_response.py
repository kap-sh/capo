"""Generated from Smithy shape ``com.amazonaws.route53#ListCidrCollectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.collection_summaries
    import capo_route_53.types.pagination_token


class ListCidrCollectionsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_route_53.types.pagination_token.PaginationToken"]
    """<p>An opaque pagination token to indicate where the service is to begin enumerating results.</p> <p>If no value is provided, the listing of results starts from the beginning.</p>"""
    cidr_collections: NotRequired[
        "capo_route_53.types.collection_summaries.CollectionSummaries"
    ]
    """<p>A complex type with information about the CIDR collection.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListCidrCollectionsResponse:
    out: ListCidrCollectionsResponse = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_cidr_collections = el.find("CidrCollections")
    if child_cidr_collections is not None:
        import capo_route_53.types.collection_summaries

        out["cidr_collections"] = (
            capo_route_53.types.collection_summaries._deserialize_xml(
                child_cidr_collections
            )
        )
    return out
