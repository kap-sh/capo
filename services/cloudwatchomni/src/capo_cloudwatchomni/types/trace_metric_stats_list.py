"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TraceMetricStatsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.trace_metric_stats

TraceMetricStatsList: TypeAlias = list[
    "capo_cloudwatchomni.types.trace_metric_stats.TraceMetricStats"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraceMetricStatsList) -> list:
    import capo_cloudwatchomni.types.trace_metric_stats

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.trace_metric_stats.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> TraceMetricStatsList:
    import capo_cloudwatchomni.types.trace_metric_stats

    out: TraceMetricStatsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.trace_metric_stats.deserialize_cbor(item))
    return out
