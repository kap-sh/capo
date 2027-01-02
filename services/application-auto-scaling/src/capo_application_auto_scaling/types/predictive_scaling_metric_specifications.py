"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#PredictiveScalingMetricSpecifications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.predictive_scaling_metric_specification

PredictiveScalingMetricSpecifications: TypeAlias = list[
    "capo_application_auto_scaling.types.predictive_scaling_metric_specification.PredictiveScalingMetricSpecification"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PredictiveScalingMetricSpecifications) -> list:
    import capo_application_auto_scaling.types.predictive_scaling_metric_specification

    out: list = []
    for item in value:
        out.append(
            capo_application_auto_scaling.types.predictive_scaling_metric_specification._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> PredictiveScalingMetricSpecifications:
    import capo_application_auto_scaling.types.predictive_scaling_metric_specification

    out: PredictiveScalingMetricSpecifications = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_auto_scaling.types.predictive_scaling_metric_specification._deserialize_aws_json_1_1(
                item
            )
        )
    return out
