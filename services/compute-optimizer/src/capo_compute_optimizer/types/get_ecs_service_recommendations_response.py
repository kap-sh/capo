"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#GetECSServiceRecommendationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.ecs_service_recommendations
    import capo_compute_optimizer.types.get_recommendation_errors
    import capo_compute_optimizer.types.next_token


class GetECSServiceRecommendationsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_compute_optimizer.types.next_token.NextToken"]
    """<p> The token to advance to the next page of Amazon ECS service recommendations. </p>"""
    ecs_service_recommendations: NotRequired[
        "capo_compute_optimizer.types.ecs_service_recommendations.ECSServiceRecommendations"
    ]
    """<p> An array of objects that describe the Amazon ECS service recommendations. </p>"""
    errors: NotRequired[
        "capo_compute_optimizer.types.get_recommendation_errors.GetRecommendationErrors"
    ]
    """<p> An array of objects that describe errors of the request. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetECSServiceRecommendationsResponse:
    out: GetECSServiceRecommendationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("ecsServiceRecommendations") is not None:
        import capo_compute_optimizer.types.ecs_service_recommendations

        out["ecs_service_recommendations"] = (
            capo_compute_optimizer.types.ecs_service_recommendations._deserialize_aws_json_1_0(
                data["ecsServiceRecommendations"]
            )
        )
    if data.get("errors") is not None:
        import capo_compute_optimizer.types.get_recommendation_errors

        out["errors"] = (
            capo_compute_optimizer.types.get_recommendation_errors._deserialize_aws_json_1_0(
                data["errors"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetECSServiceRecommendationsResponse:
    out: GetECSServiceRecommendationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("ecsServiceRecommendations") is not None:
        import capo_compute_optimizer.types.ecs_service_recommendations

        out["ecs_service_recommendations"] = (
            capo_compute_optimizer.types.ecs_service_recommendations._deserialize_cbor(
                data["ecsServiceRecommendations"]
            )
        )
    if data.get("errors") is not None:
        import capo_compute_optimizer.types.get_recommendation_errors

        out["errors"] = (
            capo_compute_optimizer.types.get_recommendation_errors._deserialize_cbor(
                data["errors"]
            )
        )
    return out
