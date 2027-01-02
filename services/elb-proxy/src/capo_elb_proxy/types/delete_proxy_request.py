"""Generated from Smithy shape ``com.amazonaws.elbproxy#DeleteProxyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_identifier


class DeleteProxyRequest(TypedDict, closed=True):
    proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier"
    """The Amazon Resource Name (ARN) of the proxy."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteProxyRequest) -> dict:
    out: dict = {}
    out["proxyIdentifier"] = value["proxy_identifier"]
    return out
