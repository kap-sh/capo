"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#TargetTrackingMetricDataQueries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.target_tracking_metric_data_query

TargetTrackingMetricDataQueries: TypeAlias = list[
    "capo_application_auto_scaling.types.target_tracking_metric_data_query.TargetTrackingMetricDataQuery"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetTrackingMetricDataQueries) -> list:
    import capo_application_auto_scaling.types.target_tracking_metric_data_query

    out: list = []
    for item in value:
        out.append(
            capo_application_auto_scaling.types.target_tracking_metric_data_query._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> TargetTrackingMetricDataQueries:
    import capo_application_auto_scaling.types.target_tracking_metric_data_query

    out: TargetTrackingMetricDataQueries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_auto_scaling.types.target_tracking_metric_data_query._deserialize_aws_json_1_1(
                item
            )
        )
    return out
