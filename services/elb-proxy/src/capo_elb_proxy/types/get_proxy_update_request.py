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
def _serialize_cbor(value: GetProxyUpdateRequest) -> dict:
    out: dict = {}
    out["proxyIdentifier"] = value["proxy_identifier"]
    out["updateIdentifier"] = value["update_identifier"]
    return out
