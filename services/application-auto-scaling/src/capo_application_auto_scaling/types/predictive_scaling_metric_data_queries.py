"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#PredictiveScalingMetricDataQueries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.predictive_scaling_metric_data_query

PredictiveScalingMetricDataQueries: TypeAlias = list[
    "capo_application_auto_scaling.types.predictive_scaling_metric_data_query.PredictiveScalingMetricDataQuery"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PredictiveScalingMetricDataQueries) -> list:
    import capo_application_auto_scaling.types.predictive_scaling_metric_data_query

    out: list = []
    for item in value:
        out.append(
            capo_application_auto_scaling.types.predictive_scaling_metric_data_query._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> PredictiveScalingMetricDataQueries:
    import capo_application_auto_scaling.types.predictive_scaling_metric_data_query

    out: PredictiveScalingMetricDataQueries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_auto_scaling.types.predictive_scaling_metric_data_query._deserialize_aws_json_1_1(
                item
            )
        )
    return out
