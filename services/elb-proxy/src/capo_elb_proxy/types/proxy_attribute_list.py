"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.attribute

ProxyAttributeList: TypeAlias = list["capo_elb_proxy.types.attribute.Attribute"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyAttributeList) -> list:
    import capo_elb_proxy.types.attribute

    out: list = []
    for item in value:
        out.append(capo_elb_proxy.types.attribute.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ProxyAttributeList:
    import capo_elb_proxy.types.attribute

    out: ProxyAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elb_proxy.types.attribute.deserialize_cbor(item))
    return out
