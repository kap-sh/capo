"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_summary

ProxySummaryList: TypeAlias = list["capo_elb_proxy.types.proxy_summary.ProxySummary"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ProxySummaryList:
    import capo_elb_proxy.types.proxy_summary

    out: ProxySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elb_proxy.types.proxy_summary._deserialize_cbor(item))
    return out
