"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#TargetTrackingMetricDimensions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.target_tracking_metric_dimension

TargetTrackingMetricDimensions: TypeAlias = list[
    "capo_application_auto_scaling.types.target_tracking_metric_dimension.TargetTrackingMetricDimension"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetTrackingMetricDimensions) -> list:
    import capo_application_auto_scaling.types.target_tracking_metric_dimension

    out: list = []
    for item in value:
        out.append(
            capo_application_auto_scaling.types.target_tracking_metric_dimension._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> TargetTrackingMetricDimensions:
    import capo_application_auto_scaling.types.target_tracking_metric_dimension

    out: TargetTrackingMetricDimensions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_auto_scaling.types.target_tracking_metric_dimension._deserialize_aws_json_1_1(
                item
            )
        )
    return out
