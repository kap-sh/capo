"""Generated from Smithy shape ``com.amazonaws.sagemaker#RecommendationJobInferenceBenchmark``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.endpoint_output_configuration
    import capo_sagemaker.types.inference_metrics
    import capo_sagemaker.types.invocation_end_time
    import capo_sagemaker.types.invocation_start_time
    import capo_sagemaker.types.model_configuration
    import capo_sagemaker.types.recommendation_failure_reason
    import capo_sagemaker.types.recommendation_metrics


class RecommendationJobInferenceBenchmark(TypedDict, closed=True):
    metrics: NotRequired[
        "capo_sagemaker.types.recommendation_metrics.RecommendationMetrics"
    ]
    endpoint_metrics: NotRequired[
        "capo_sagemaker.types.inference_metrics.InferenceMetrics"
    ]
    endpoint_configuration: NotRequired[
        "capo_sagemaker.types.endpoint_output_configuration.EndpointOutputConfiguration"
    ]
    model_configuration: NotRequired[
        "capo_sagemaker.types.model_configuration.ModelConfiguration"
    ]
    failure_reason: NotRequired[
        "capo_sagemaker.types.recommendation_failure_reason.RecommendationFailureReason"
    ]
    """<p>The reason why a benchmark failed.</p>"""
    invocation_end_time: NotRequired[
        "capo_sagemaker.types.invocation_end_time.InvocationEndTime"
    ]
    """<p>A timestamp that shows when the benchmark completed.</p>"""
    invocation_start_time: NotRequired[
        "capo_sagemaker.types.invocation_start_time.InvocationStartTime"
    ]
    """<p>A timestamp that shows when the benchmark started.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RecommendationJobInferenceBenchmark:
    out: RecommendationJobInferenceBenchmark = {}  # type: ignore[typeddict-item]
    if data.get("Metrics") is not None:
        import capo_sagemaker.types.recommendation_metrics

        out["metrics"] = (
            capo_sagemaker.types.recommendation_metrics._deserialize_aws_json_1_1(
                data["Metrics"]
            )
        )
    if data.get("EndpointMetrics") is not None:
        import capo_sagemaker.types.inference_metrics

        out["endpoint_metrics"] = (
            capo_sagemaker.types.inference_metrics._deserialize_aws_json_1_1(
                data["EndpointMetrics"]
            )
        )
    if data.get("EndpointConfiguration") is not None:
        import capo_sagemaker.types.endpoint_output_configuration

        out["endpoint_configuration"] = (
            capo_sagemaker.types.endpoint_output_configuration._deserialize_aws_json_1_1(
                data["EndpointConfiguration"]
            )
        )
    if data.get("ModelConfiguration") is not None:
        import capo_sagemaker.types.model_configuration

        out["model_configuration"] = (
            capo_sagemaker.types.model_configuration._deserialize_aws_json_1_1(
                data["ModelConfiguration"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("InvocationEndTime") is not None:
        import capo_sagemaker.types.invocation_end_time

        out["invocation_end_time"] = (
            capo_sagemaker.types.invocation_end_time._deserialize_aws_json_1_1(
                data["InvocationEndTime"]
            )
        )
    if data.get("InvocationStartTime") is not None:
        import capo_sagemaker.types.invocation_start_time

        out["invocation_start_time"] = (
            capo_sagemaker.types.invocation_start_time._deserialize_aws_json_1_1(
                data["InvocationStartTime"]
            )
        )
    return out
