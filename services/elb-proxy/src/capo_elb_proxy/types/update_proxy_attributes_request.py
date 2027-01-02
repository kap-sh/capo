"""Generated from Smithy shape ``com.amazonaws.elbproxy#UpdateProxyAttributesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_attribute_list
    import capo_elb_proxy.types.proxy_identifier


class UpdateProxyAttributesRequest(TypedDict, closed=True):
    proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier"
    """The Amazon Resource Name (ARN) of the proxy."""
    attributes: "capo_elb_proxy.types.proxy_attribute_list.ProxyAttributeList"
    """The attributes to update. Attributes that you don't specify are unchanged."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateProxyAttributesRequest) -> dict:
    out: dict = {}
    out["proxyIdentifier"] = value["proxy_identifier"]
    import capo_elb_proxy.types.proxy_attribute_list

    out["attributes"] = capo_elb_proxy.types.proxy_attribute_list._serialize_cbor(
        value["attributes"]
    )
    return out
