"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_version_summary

ProxyVersionSummaryList: TypeAlias = list[
    "capo_elb_proxy.types.proxy_version_summary.ProxyVersionSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ProxyVersionSummaryList:
    import capo_elb_proxy.types.proxy_version_summary

    out: ProxyVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elb_proxy.types.proxy_version_summary._deserialize_cbor(item))
    return out
