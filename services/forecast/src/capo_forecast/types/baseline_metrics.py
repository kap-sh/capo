"""Generated from Smithy shape ``com.amazonaws.forecast#BaselineMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.baseline_metric

BaselineMetrics: TypeAlias = list["capo_forecast.types.baseline_metric.BaselineMetric"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BaselineMetrics:
    import capo_forecast.types.baseline_metric

    out: BaselineMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(capo_forecast.types.baseline_metric._deserialize_aws_json_1_1(item))
    return out
