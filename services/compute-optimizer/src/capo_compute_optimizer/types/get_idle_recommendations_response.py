"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#GetIdleRecommendationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.idle_recommendation_errors
    import capo_compute_optimizer.types.idle_recommendations
    import capo_compute_optimizer.types.next_token


class GetIdleRecommendationsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_compute_optimizer.types.next_token.NextToken"]
    """<p>The token to advance to the next page of idle resource recommendations.</p>"""
    idle_recommendations: NotRequired[
        "capo_compute_optimizer.types.idle_recommendations.IdleRecommendations"
    ]
    """<p>An array of objects that describe the idle resource recommendations.</p>"""
    errors: NotRequired[
        "capo_compute_optimizer.types.idle_recommendation_errors.IdleRecommendationErrors"
    ]
    """<p>An array of objects that describe errors of the request.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetIdleRecommendationsResponse:
    out: GetIdleRecommendationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("idleRecommendations") is not None:
        import capo_compute_optimizer.types.idle_recommendations

        out["idle_recommendations"] = (
            capo_compute_optimizer.types.idle_recommendations._deserialize_aws_json_1_0(
                data["idleRecommendations"]
            )
        )
    if data.get("errors") is not None:
        import capo_compute_optimizer.types.idle_recommendation_errors

        out["errors"] = (
            capo_compute_optimizer.types.idle_recommendation_errors._deserialize_aws_json_1_0(
                data["errors"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetIdleRecommendationsResponse:
    out: GetIdleRecommendationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("idleRecommendations") is not None:
        import capo_compute_optimizer.types.idle_recommendations

        out["idle_recommendations"] = (
            capo_compute_optimizer.types.idle_recommendations._deserialize_cbor(
                data["idleRecommendations"]
            )
        )
    if data.get("errors") is not None:
        import capo_compute_optimizer.types.idle_recommendation_errors

        out["errors"] = (
            capo_compute_optimizer.types.idle_recommendation_errors._deserialize_cbor(
                data["errors"]
            )
        )
    return out
