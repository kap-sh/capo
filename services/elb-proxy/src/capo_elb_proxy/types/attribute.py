"""Generated from Smithy shape ``com.amazonaws.elbproxy#Attribute``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_attribute_key
    import capo_elb_proxy.types.proxy_attribute_value


class Attribute(TypedDict, closed=True):
    key: "capo_elb_proxy.types.proxy_attribute_key.ProxyAttributeKey"
    """The key of the attribute."""
    value: "capo_elb_proxy.types.proxy_attribute_value.ProxyAttributeValue"
    """The value of the attribute."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Attribute) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    out["value"] = value["value"]
    return out


def deserialize_cbor(data: dict) -> Attribute:
    out: Attribute = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    else:
        out["key"] = ""
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    return out
