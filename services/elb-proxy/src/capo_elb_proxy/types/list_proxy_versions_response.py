"""Generated from Smithy shape ``com.amazonaws.elbproxy#ListProxyVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.next_token
    import capo_elb_proxy.types.proxy_version_summary_list


class ListProxyVersionsResponse(TypedDict, closed=True):
    items: "capo_elb_proxy.types.proxy_version_summary_list.ProxyVersionSummaryList"
    """Information about the proxy versions."""
    next_token: NotRequired["capo_elb_proxy.types.next_token.NextToken"]
    """If there are additional results, a pagination token for the next page of results."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListProxyVersionsResponse) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.proxy_version_summary_list

    out["items"] = capo_elb_proxy.types.proxy_version_summary_list.serialize_cbor(
        value["items"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListProxyVersionsResponse:
    out: ListProxyVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_elb_proxy.types.proxy_version_summary_list

        out["items"] = capo_elb_proxy.types.proxy_version_summary_list.deserialize_cbor(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
