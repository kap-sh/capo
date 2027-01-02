"""Generated from Smithy shape ``com.amazonaws.forecast#MetricResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.metric_result

MetricResults: TypeAlias = list["capo_forecast.types.metric_result.MetricResult"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MetricResults:
    import capo_forecast.types.metric_result

    out: MetricResults = []
    for item in data:
        if item is None:
            continue
        out.append(capo_forecast.types.metric_result._deserialize_aws_json_1_1(item))
    return out
