"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListSSERegionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.max_results
    import capo_networkmanager.types.next_token
    import capo_networkmanager.types.sse_vendor


class ListSSERegionsRequest(TypedDict, closed=True):
    sse_vendor: "capo_networkmanager.types.sse_vendor.SseVendor"
    """<p>The SSE provider.</p>"""
    max_results: NotRequired["capo_networkmanager.types.max_results.MaxResults"]
    """<p>The maximum number of results to return.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSSERegionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSSERegionsRequest:
    out: ListSSERegionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("SseVendor") is not None:
        out["sse_vendor"] = data["SseVendor"]
    else:
        out["sse_vendor"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
