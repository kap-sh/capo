"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.attribute

ProxyAttributeList: TypeAlias = list["capo_elb_proxy.types.attribute.Attribute"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProxyAttributeList) -> list:
    import capo_elb_proxy.types.attribute

    out: list = []
    for item in value:
        out.append(capo_elb_proxy.types.attribute._serialize_cbor(item))
    return out
