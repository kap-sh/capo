"""Generated from Smithy shape ``com.amazonaws.lightsail#MetricStatisticList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.metric_statistic

MetricStatisticList: TypeAlias = list[
    "capo_lightsail.types.metric_statistic.MetricStatistic"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MetricStatisticList) -> list:
    import capo_lightsail.types.metric_statistic

    out: list = []
    for item in value:
        out.append(capo_lightsail.types.metric_statistic._serialize_aws_json_1_1(item))
    return out
