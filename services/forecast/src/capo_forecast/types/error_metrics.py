"""Generated from Smithy shape ``com.amazonaws.forecast#ErrorMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.error_metric

ErrorMetrics: TypeAlias = list["capo_forecast.types.error_metric.ErrorMetric"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ErrorMetrics:
    import capo_forecast.types.error_metric

    out: ErrorMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(capo_forecast.types.error_metric._deserialize_aws_json_1_1(item))
    return out
