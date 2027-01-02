"""Generated from Smithy shape ``com.amazonaws.sagemaker#EndpointPerformance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.endpoint_info
    import capo_sagemaker.types.inference_metrics


class EndpointPerformance(TypedDict, closed=True):
    metrics: NotRequired["capo_sagemaker.types.inference_metrics.InferenceMetrics"]
    """<p>The metrics for an existing endpoint.</p>"""
    endpoint_info: NotRequired["capo_sagemaker.types.endpoint_info.EndpointInfo"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EndpointPerformance:
    out: EndpointPerformance = {}  # type: ignore[typeddict-item]
    if data.get("Metrics") is not None:
        import capo_sagemaker.types.inference_metrics

        out["metrics"] = (
            capo_sagemaker.types.inference_metrics._deserialize_aws_json_1_1(
                data["Metrics"]
            )
        )
    if data.get("EndpointInfo") is not None:
        import capo_sagemaker.types.endpoint_info

        out["endpoint_info"] = (
            capo_sagemaker.types.endpoint_info._deserialize_aws_json_1_1(
                data["EndpointInfo"]
            )
        )
    return out
