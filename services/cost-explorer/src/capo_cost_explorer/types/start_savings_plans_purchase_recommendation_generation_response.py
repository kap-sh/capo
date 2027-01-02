"""Generated from Smithy shape ``com.amazonaws.costexplorer#StartSavingsPlansPurchaseRecommendationGenerationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.recommendation_id
    import capo_cost_explorer.types.zoned_date_time


class StartSavingsPlansPurchaseRecommendationGenerationResponse(TypedDict, closed=True):
    recommendation_id: NotRequired[
        "capo_cost_explorer.types.recommendation_id.RecommendationId"
    ]
    """<p>The ID for this specific recommendation.</p>"""
    generation_started_time: NotRequired[
        "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
    ]
    """<p>The start time of the recommendation generation.</p>"""
    estimated_completion_time: NotRequired[
        "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
    ]
    """<p>The estimated time for when the recommendation generation will complete.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> StartSavingsPlansPurchaseRecommendationGenerationResponse:
    out: StartSavingsPlansPurchaseRecommendationGenerationResponse = {}  # type: ignore[typeddict-item]
    if data.get("RecommendationId") is not None:
        out["recommendation_id"] = data["RecommendationId"]
    if data.get("GenerationStartedTime") is not None:
        out["generation_started_time"] = data["GenerationStartedTime"]
    if data.get("EstimatedCompletionTime") is not None:
        out["estimated_completion_time"] = data["EstimatedCompletionTime"]
    return out
