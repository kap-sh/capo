"""Generated from Smithy shape ``com.amazonaws.iotwireless#MetricQueryValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.metric_query_value

MetricQueryValues: TypeAlias = list[
    "capo_iot_wireless.types.metric_query_value.MetricQueryValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetricQueryValues:
    import capo_iot_wireless.types.metric_query_value

    out: MetricQueryValues = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_wireless.types.metric_query_value._deserialize_json(item))
    return out
