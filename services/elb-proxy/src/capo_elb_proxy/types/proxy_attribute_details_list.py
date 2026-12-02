"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyAttributeDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.attribute_details

ProxyAttributeDetailsList: TypeAlias = list[
    "capo_elb_proxy.types.attribute_details.AttributeDetails"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyAttributeDetailsList) -> list:
    import capo_elb_proxy.types.attribute_details

    out: list = []
    for item in value:
        out.append(capo_elb_proxy.types.attribute_details.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ProxyAttributeDetailsList:
    import capo_elb_proxy.types.attribute_details

    out: ProxyAttributeDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elb_proxy.types.attribute_details.deserialize_cbor(item))
    return out
