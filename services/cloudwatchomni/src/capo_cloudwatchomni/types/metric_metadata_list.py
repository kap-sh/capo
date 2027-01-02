"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#MetricMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.metric_metadata

MetricMetadataList: TypeAlias = list[
    "capo_cloudwatchomni.types.metric_metadata.MetricMetadata"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MetricMetadataList:
    import capo_cloudwatchomni.types.metric_metadata

    out: MetricMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.metric_metadata._deserialize_cbor(item))
    return out
