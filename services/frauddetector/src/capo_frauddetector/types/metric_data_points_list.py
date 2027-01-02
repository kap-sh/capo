"""Generated from Smithy shape ``com.amazonaws.frauddetector#metricDataPointsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.metric_data_point

metricDataPointsList: TypeAlias = list[
    "capo_frauddetector.types.metric_data_point.MetricDataPoint"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> metricDataPointsList:
    import capo_frauddetector.types.metric_data_point

    out: metricDataPointsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.metric_data_point._deserialize_aws_json_1_1(item)
        )
    return out
