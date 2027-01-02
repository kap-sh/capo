"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListLookupsRequest``."""

from typing_extensions import NotRequired, TypedDict


class ListLookupsRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """The maximum number of lookup tables to return per page."""
    next_token: NotRequired["str"]
    """A token to retrieve the next page of results."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListLookupsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
