"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListSpacesForOrganizationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.next_token


class ListSpacesForOrganizationInput(TypedDict, closed=True):
    next_token: NotRequired["capo_cloudwatchomni.types.next_token.NextToken"]
    """A token to retrieve the next page of results. Tokens expire after 24 hours."""
    max_results: NotRequired["int"]
    """The maximum number of spaces to return per page. Defaults to 100."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListSpacesForOrganizationInput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
