"""Generated from Smithy shape ``com.amazonaws.elbproxy#ListProxiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.next_token


class ListProxiesRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """The maximum number of results to return."""
    next_token: NotRequired["capo_elb_proxy.types.next_token.NextToken"]
    """A pagination token for the next page of results."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListProxiesRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListProxiesRequest:
    out: ListProxiesRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
