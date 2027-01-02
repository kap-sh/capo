"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TraceAttributeStatsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.trace_attribute_stats

TraceAttributeStatsList: TypeAlias = list[
    "capo_cloudwatchomni.types.trace_attribute_stats.TraceAttributeStats"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TraceAttributeStatsList:
    import capo_cloudwatchomni.types.trace_attribute_stats

    out: TraceAttributeStatsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatchomni.types.trace_attribute_stats._deserialize_cbor(item)
        )
    return out
