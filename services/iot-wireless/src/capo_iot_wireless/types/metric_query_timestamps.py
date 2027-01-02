"""Generated from Smithy shape ``com.amazonaws.iotwireless#MetricQueryTimestamps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.metric_query_timestamp

MetricQueryTimestamps: TypeAlias = list[
    "capo_iot_wireless.types.metric_query_timestamp.MetricQueryTimestamp"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetricQueryTimestamps:
    import capo_iot_wireless.types.metric_query_timestamp

    out: MetricQueryTimestamps = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_wireless.types.metric_query_timestamp._deserialize_json(item)
        )
    return out
