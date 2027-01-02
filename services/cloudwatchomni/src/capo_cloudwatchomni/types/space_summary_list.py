"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SpaceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.space_summary

SpaceSummaryList: TypeAlias = list[
    "capo_cloudwatchomni.types.space_summary.SpaceSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SpaceSummaryList:
    import capo_cloudwatchomni.types.space_summary

    out: SpaceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.space_summary._deserialize_cbor(item))
    return out
