"""Generated from Smithy shape ``com.amazonaws.devopsguru#TimestampMetricValuePairList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.timestamp_metric_value_pair

TimestampMetricValuePairList: TypeAlias = list[
    "capo_devops_guru.types.timestamp_metric_value_pair.TimestampMetricValuePair"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TimestampMetricValuePairList:
    import capo_devops_guru.types.timestamp_metric_value_pair

    out: TimestampMetricValuePairList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.timestamp_metric_value_pair._deserialize_json(item)
        )
    return out
