"""Generated from Smithy shape ``com.amazonaws.elbproxy#GetProxyUpdateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_identifier
    import capo_elb_proxy.types.proxy_update_identifier


class GetProxyUpdateRequest(TypedDict, closed=True):
    proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier"
    """The Amazon Resource Name (ARN) of the proxy."""
    update_identifier: (
        "capo_elb_proxy.types.proxy_update_identifier.ProxyUpdateIdentifier"
    )
    """The ID of the update."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetProxyUpdateRequest) -> dict:
    out: dict = {}
    out["proxyIdentifier"] = value["proxy_identifier"]
    out["updateIdentifier"] = value["update_identifier"]
    return out


def deserialize_cbor(data: dict) -> GetProxyUpdateRequest:
    out: GetProxyUpdateRequest = {}  # type: ignore[typeddict-item]
    if data.get("proxyIdentifier") is not None:
        out["proxy_identifier"] = data["proxyIdentifier"]
    else:
        out["proxy_identifier"] = ""
    if data.get("updateIdentifier") is not None:
        out["update_identifier"] = data["updateIdentifier"]
    else:
        out["update_identifier"] = ""
    return out
