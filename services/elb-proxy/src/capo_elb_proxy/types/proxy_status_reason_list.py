"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyStatusReasonList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_status_reason

ProxyStatusReasonList: TypeAlias = list[
    "capo_elb_proxy.types.proxy_status_reason.ProxyStatusReason"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyStatusReasonList) -> list:
    import capo_elb_proxy.types.proxy_status_reason

    out: list = []
    for item in value:
        out.append(capo_elb_proxy.types.proxy_status_reason.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ProxyStatusReasonList:
    import capo_elb_proxy.types.proxy_status_reason

    out: ProxyStatusReasonList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elb_proxy.types.proxy_status_reason.deserialize_cbor(item))
    return out
