"""Generated from Smithy shape ``com.amazonaws.sagemaker#GetScalingConfigurationRecommendationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.dynamic_scaling_configuration
    import capo_sagemaker.types.endpoint_name
    import capo_sagemaker.types.recommendation_job_name
    import capo_sagemaker.types.scaling_policy_metric
    import capo_sagemaker.types.scaling_policy_objective
    import capo_sagemaker.types.string
    import capo_sagemaker.types.utilization_percentage_per_core


class GetScalingConfigurationRecommendationResponse(TypedDict, closed=True):
    inference_recommendations_job_name: NotRequired[
        "capo_sagemaker.types.recommendation_job_name.RecommendationJobName"
    ]
    """<p>The name of a previously completed Inference Recommender job.</p>"""
    recommendation_id: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The recommendation ID of a previously completed inference recommendation.</p>"""
    endpoint_name: NotRequired["capo_sagemaker.types.endpoint_name.EndpointName"]
    """<p>The name of an endpoint benchmarked during a previously completed Inference Recommender job.</p>"""
    target_cpu_utilization_per_core: NotRequired[
        "capo_sagemaker.types.utilization_percentage_per_core.UtilizationPercentagePerCore"
    ]
    """<p>The percentage of how much utilization you want an instance to use before autoscaling, which you specified in the request. The default value is 50%.</p>"""
    scaling_policy_objective: NotRequired[
        "capo_sagemaker.types.scaling_policy_objective.ScalingPolicyObjective"
    ]
    """<p>An object representing the anticipated traffic pattern for an endpoint that you specified in the request.</p>"""
    metric: NotRequired[
        "capo_sagemaker.types.scaling_policy_metric.ScalingPolicyMetric"
    ]
    """<p>An object with a list of metrics that were benchmarked during the previously completed Inference Recommender job.</p>"""
    dynamic_scaling_configuration: NotRequired[
        "capo_sagemaker.types.dynamic_scaling_configuration.DynamicScalingConfiguration"
    ]
    """<p>An object with the recommended values for you to specify when creating an autoscaling policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> GetScalingConfigurationRecommendationResponse:
    out: GetScalingConfigurationRecommendationResponse = {}  # type: ignore[typeddict-item]
    if data.get("InferenceRecommendationsJobName") is not None:
        out["inference_recommendations_job_name"] = data[
            "InferenceRecommendationsJobName"
        ]
    if data.get("RecommendationId") is not None:
        out["recommendation_id"] = data["RecommendationId"]
    if data.get("EndpointName") is not None:
        out["endpoint_name"] = data["EndpointName"]
    if data.get("TargetCpuUtilizationPerCore") is not None:
        out["target_cpu_utilization_per_core"] = data["TargetCpuUtilizationPerCore"]
    if data.get("ScalingPolicyObjective") is not None:
        import capo_sagemaker.types.scaling_policy_objective

        out["scaling_policy_objective"] = (
            capo_sagemaker.types.scaling_policy_objective._deserialize_aws_json_1_1(
                data["ScalingPolicyObjective"]
            )
        )
    if data.get("Metric") is not None:
        import capo_sagemaker.types.scaling_policy_metric

        out["metric"] = (
            capo_sagemaker.types.scaling_policy_metric._deserialize_aws_json_1_1(
                data["Metric"]
            )
        )
    if data.get("DynamicScalingConfiguration") is not None:
        import capo_sagemaker.types.dynamic_scaling_configuration

        out["dynamic_scaling_configuration"] = (
            capo_sagemaker.types.dynamic_scaling_configuration._deserialize_aws_json_1_1(
                data["DynamicScalingConfiguration"]
            )
        )
    return out
