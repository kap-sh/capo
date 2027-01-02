"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AlertSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.alert_summary

AlertSummaryList: TypeAlias = list[
    "capo_cloudwatchomni.types.alert_summary.AlertSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AlertSummaryList:
    import capo_cloudwatchomni.types.alert_summary

    out: AlertSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.alert_summary._deserialize_cbor(item))
    return out
