"""Generated from Smithy shape ``com.amazonaws.context#ListAgentContextsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.max_results
    import capo_context.types.pagination_token


class ListAgentContextsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_context.types.max_results.MaxResults"]
    """<p>Maximum number of results per page (upper bound, not a target). Defaults to 50 when absent. The service might return fewer items.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>Opaque pagination cursor from a prior response. Omit for the first page.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListAgentContextsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListAgentContextsRequest:
    out: ListAgentContextsRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
