"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyUpdateSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_update_summary

ProxyUpdateSummaryList: TypeAlias = list[
    "capo_elb_proxy.types.proxy_update_summary.ProxyUpdateSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyUpdateSummaryList) -> list:
    import capo_elb_proxy.types.proxy_update_summary

    out: list = []
    for item in value:
        out.append(capo_elb_proxy.types.proxy_update_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ProxyUpdateSummaryList:
    import capo_elb_proxy.types.proxy_update_summary

    out: ProxyUpdateSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elb_proxy.types.proxy_update_summary.deserialize_cbor(item))
    return out
