"""Generated from Smithy shape ``com.amazonaws.connect#MetricThresholdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.metric_threshold

MetricThresholdList: TypeAlias = list[
    "capo_connect.types.metric_threshold.MetricThreshold"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MetricThresholdList) -> list:
    import capo_connect.types.metric_threshold

    out: list = []
    for item in value:
        out.append(capo_connect.types.metric_threshold._serialize_json(item))
    return out


def _deserialize_json(data: list) -> MetricThresholdList:
    import capo_connect.types.metric_threshold

    out: MetricThresholdList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.metric_threshold._deserialize_json(item))
    return out
