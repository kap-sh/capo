"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_summary

ProxySummaryList: TypeAlias = list["capo_elb_proxy.types.proxy_summary.ProxySummary"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxySummaryList) -> list:
    import capo_elb_proxy.types.proxy_summary

    out: list = []
    for item in value:
        out.append(capo_elb_proxy.types.proxy_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ProxySummaryList:
    import capo_elb_proxy.types.proxy_summary

    out: ProxySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elb_proxy.types.proxy_summary.deserialize_cbor(item))
    return out
