"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SessionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.session_summary

SessionSummaryList: TypeAlias = list[
    "capo_cloudwatchomni.types.session_summary.SessionSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SessionSummaryList:
    import capo_cloudwatchomni.types.session_summary

    out: SessionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.session_summary._deserialize_cbor(item))
    return out
