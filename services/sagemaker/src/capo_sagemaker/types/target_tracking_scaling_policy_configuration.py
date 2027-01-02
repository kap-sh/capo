"""Generated from Smithy shape ``com.amazonaws.sagemaker#TargetTrackingScalingPolicyConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.double
    import capo_sagemaker.types.metric_specification


class TargetTrackingScalingPolicyConfiguration(TypedDict, closed=True):
    metric_specification: NotRequired[
        "capo_sagemaker.types.metric_specification.MetricSpecification"
    ]
    """<p>An object containing information about a metric.</p>"""
    target_value: NotRequired["capo_sagemaker.types.double.Double"]
    """<p>The recommended target value to specify for the metric when creating a scaling policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TargetTrackingScalingPolicyConfiguration:
    out: TargetTrackingScalingPolicyConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("MetricSpecification") is not None:
        import capo_sagemaker.types.metric_specification

        out["metric_specification"] = (
            capo_sagemaker.types.metric_specification._deserialize_aws_json_1_1(
                data["MetricSpecification"]
            )
        )
    if data.get("TargetValue") is not None:
        out["target_value"] = float(data["TargetValue"])
    return out
