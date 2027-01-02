"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.endpoint_output_configuration
    import capo_sagemaker.types.invocation_end_time
    import capo_sagemaker.types.invocation_start_time
    import capo_sagemaker.types.model_configuration
    import capo_sagemaker.types.recommendation_metrics
    import capo_sagemaker.types.string


class InferenceRecommendation(TypedDict, closed=True):
    recommendation_id: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The recommendation ID which uniquely identifies each recommendation.</p>"""
    metrics: NotRequired[
        "capo_sagemaker.types.recommendation_metrics.RecommendationMetrics"
    ]
    """<p>The metrics used to decide what recommendation to make.</p>"""
    endpoint_configuration: NotRequired[
        "capo_sagemaker.types.endpoint_output_configuration.EndpointOutputConfiguration"
    ]
    """<p>Defines the endpoint configuration parameters.</p>"""
    model_configuration: NotRequired[
        "capo_sagemaker.types.model_configuration.ModelConfiguration"
    ]
    """<p>Defines the model configuration.</p>"""
    invocation_end_time: NotRequired[
        "capo_sagemaker.types.invocation_end_time.InvocationEndTime"
    ]
    """<p>A timestamp that shows when the benchmark completed.</p>"""
    invocation_start_time: NotRequired[
        "capo_sagemaker.types.invocation_start_time.InvocationStartTime"
    ]
    """<p>A timestamp that shows when the benchmark started.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InferenceRecommendation:
    out: InferenceRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("RecommendationId") is not None:
        out["recommendation_id"] = data["RecommendationId"]
    if data.get("Metrics") is not None:
        import capo_sagemaker.types.recommendation_metrics

        out["metrics"] = (
            capo_sagemaker.types.recommendation_metrics._deserialize_aws_json_1_1(
                data["Metrics"]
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
