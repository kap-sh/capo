"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TraceAttributeStatsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.trace_attribute_stats

TraceAttributeStatsList: TypeAlias = list[
    "capo_cloudwatchomni.types.trace_attribute_stats.TraceAttributeStats"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraceAttributeStatsList) -> list:
    import capo_cloudwatchomni.types.trace_attribute_stats

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.trace_attribute_stats.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> TraceAttributeStatsList:
    import capo_cloudwatchomni.types.trace_attribute_stats

    out: TraceAttributeStatsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatchomni.types.trace_attribute_stats.deserialize_cbor(item)
        )
    return out
