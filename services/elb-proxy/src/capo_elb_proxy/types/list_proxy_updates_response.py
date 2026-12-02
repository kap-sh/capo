"""Generated from Smithy shape ``com.amazonaws.elbproxy#ListProxyUpdatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.next_token
    import capo_elb_proxy.types.proxy_update_summary_list


class ListProxyUpdatesResponse(TypedDict, closed=True):
    items: "capo_elb_proxy.types.proxy_update_summary_list.ProxyUpdateSummaryList"
    """Information about the updates for the proxy."""
    next_token: NotRequired["capo_elb_proxy.types.next_token.NextToken"]
    """If there are additional results, a pagination token for the next page of results."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListProxyUpdatesResponse) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.proxy_update_summary_list

    out["items"] = capo_elb_proxy.types.proxy_update_summary_list.serialize_cbor(
        value["items"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListProxyUpdatesResponse:
    out: ListProxyUpdatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_elb_proxy.types.proxy_update_summary_list

        out["items"] = capo_elb_proxy.types.proxy_update_summary_list.deserialize_cbor(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
