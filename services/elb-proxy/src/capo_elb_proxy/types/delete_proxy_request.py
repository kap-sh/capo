"""Generated from Smithy shape ``com.amazonaws.elbproxy#DeleteProxyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_identifier


class DeleteProxyRequest(TypedDict, closed=True):
    proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier"
    """The Amazon Resource Name (ARN) of the proxy."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteProxyRequest) -> dict:
    out: dict = {}
    out["proxyIdentifier"] = value["proxy_identifier"]
    return out


def deserialize_cbor(data: dict) -> DeleteProxyRequest:
    out: DeleteProxyRequest = {}  # type: ignore[typeddict-item]
    if data.get("proxyIdentifier") is not None:
        out["proxy_identifier"] = data["proxyIdentifier"]
    else:
        out["proxy_identifier"] = ""
    return out
