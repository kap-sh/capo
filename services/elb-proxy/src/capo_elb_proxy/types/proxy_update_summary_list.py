"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyUpdateSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_update_summary

ProxyUpdateSummaryList: TypeAlias = list[
    "capo_elb_proxy.types.proxy_update_summary.ProxyUpdateSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ProxyUpdateSummaryList:
    import capo_elb_proxy.types.proxy_update_summary

    out: ProxyUpdateSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elb_proxy.types.proxy_update_summary._deserialize_cbor(item))
    return out
