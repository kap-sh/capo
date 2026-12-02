"""Generated from Smithy shape ``com.amazonaws.elbproxy#AttributeDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_attribute_key
    import capo_elb_proxy.types.proxy_attribute_value


class AttributeDetails(TypedDict, closed=True):
    key: "capo_elb_proxy.types.proxy_attribute_key.ProxyAttributeKey"
    """The key of the attribute."""
    value: "capo_elb_proxy.types.proxy_attribute_value.ProxyAttributeValue"
    """The value of the attribute."""
    default_value: NotRequired[
        "capo_elb_proxy.types.proxy_attribute_value.ProxyAttributeValue"
    ]
    """The default value of the attribute."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AttributeDetails) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    out["value"] = value["value"]
    if "default_value" in value:
        out["defaultValue"] = value["default_value"]
    return out


def deserialize_cbor(data: dict) -> AttributeDetails:
    out: AttributeDetails = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    else:
        out["key"] = ""
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    if data.get("defaultValue") is not None:
        out["default_value"] = data["defaultValue"]
    return out
