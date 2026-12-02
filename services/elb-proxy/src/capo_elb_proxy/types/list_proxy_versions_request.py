"""Generated from Smithy shape ``com.amazonaws.elbproxy#ListProxyVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.next_token
    import capo_elb_proxy.types.proxy_type


class ListProxyVersionsRequest(TypedDict, closed=True):
    type: "capo_elb_proxy.types.proxy_type.ProxyType"
    """The type of proxy."""
    max_results: NotRequired["int"]
    """The maximum number of results to return."""
    next_token: NotRequired["capo_elb_proxy.types.next_token.NextToken"]
    """A pagination token for the next page of results."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListProxyVersionsRequest) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.proxy_type

    out["type"] = capo_elb_proxy.types.proxy_type.serialize_cbor(value["type"])
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListProxyVersionsRequest:
    out: ListProxyVersionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_elb_proxy.types.proxy_type

        out["type"] = capo_elb_proxy.types.proxy_type.deserialize_cbor(data["type"])
    else:
        import typing

        out["type"] = typing.cast("capo_elb_proxy.types.proxy_type.ProxyType", "")
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
