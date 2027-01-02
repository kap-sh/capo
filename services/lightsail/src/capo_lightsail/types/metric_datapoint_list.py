"""Generated from Smithy shape ``com.amazonaws.lightsail#MetricDatapointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.metric_datapoint

MetricDatapointList: TypeAlias = list[
    "capo_lightsail.types.metric_datapoint.MetricDatapoint"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MetricDatapointList:
    import capo_lightsail.types.metric_datapoint

    out: MetricDatapointList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.metric_datapoint._deserialize_aws_json_1_1(item)
        )
    return out
