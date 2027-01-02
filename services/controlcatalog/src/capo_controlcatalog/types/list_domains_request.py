"""Generated from Smithy shape ``com.amazonaws.controlcatalog#ListDomainsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controlcatalog.types.max_list_domains_results
    import capo_controlcatalog.types.pagination_token


class ListDomainsRequest(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_controlcatalog.types.max_list_domains_results.MaxListDomainsResults"
    ]
    """<p>The maximum number of results on a page or for an API request call.</p>"""
    next_token: NotRequired[
        "capo_controlcatalog.types.pagination_token.PaginationToken"
    ]
    """<p>The pagination token that's used to fetch the next set of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListDomainsRequest) -> dict:
    out: dict = {}
    return out
