"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#GetECSServiceRecommendationProjectedMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.ecs_service_recommended_option_projected_metrics


class GetECSServiceRecommendationProjectedMetricsResponse(TypedDict, closed=True):
    recommended_option_projected_metrics: NotRequired[
        "capo_compute_optimizer.types.ecs_service_recommended_option_projected_metrics.ECSServiceRecommendedOptionProjectedMetrics"
    ]
    """<p> An array of objects that describes the projected metrics. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> GetECSServiceRecommendationProjectedMetricsResponse:
    out: GetECSServiceRecommendationProjectedMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("recommendedOptionProjectedMetrics") is not None:
        import capo_compute_optimizer.types.ecs_service_recommended_option_projected_metrics

        out["recommended_option_projected_metrics"] = (
            capo_compute_optimizer.types.ecs_service_recommended_option_projected_metrics._deserialize_aws_json_1_0(
                data["recommendedOptionProjectedMetrics"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(
    data: dict,
) -> GetECSServiceRecommendationProjectedMetricsResponse:
    out: GetECSServiceRecommendationProjectedMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("recommendedOptionProjectedMetrics") is not None:
        import capo_compute_optimizer.types.ecs_service_recommended_option_projected_metrics

        out["recommended_option_projected_metrics"] = (
            capo_compute_optimizer.types.ecs_service_recommended_option_projected_metrics._deserialize_cbor(
                data["recommendedOptionProjectedMetrics"]
            )
        )
    return out
