"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SearchPrincipalsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.domain_id
    import capo_cloudwatchomni.types.search_principals_next_token


class SearchPrincipalsInput(TypedDict, closed=True):
    domain_id: "capo_cloudwatchomni.types.domain_id.DomainId"
    """The ID of the domain to search within."""
    search_query: "str"
    """A search term to match against user names, display names, and IDs. Pass * to list all principals. Maximum 128 characters."""
    max_results: NotRequired["int"]
    """The maximum number of results to return. Defaults to 100."""
    next_token: NotRequired[
        "capo_cloudwatchomni.types.search_principals_next_token.SearchPrincipalsNextToken"
    ]
    """A token to retrieve the next page of results. Supply the same searchQuery used on the request that returned it. Tokens expire after 24 hours."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SearchPrincipalsInput) -> dict:
    out: dict = {}
    out["domainId"] = value["domain_id"]
    out["searchQuery"] = value["search_query"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
