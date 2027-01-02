"""Generated from Smithy shape ``com.amazonaws.costexplorer#GenerationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generation_status
    import capo_cost_explorer.types.recommendation_id
    import capo_cost_explorer.types.zoned_date_time


class GenerationSummary(TypedDict, closed=True):
    recommendation_id: NotRequired[
        "capo_cost_explorer.types.recommendation_id.RecommendationId"
    ]
    """<p>Indicates the ID for this specific recommendation.</p>"""
    generation_status: NotRequired[
        "capo_cost_explorer.types.generation_status.GenerationStatus"
    ]
    """<p>Indicates whether the recommendation generation succeeded, is processing, or failed.</p>"""
    generation_started_time: NotRequired[
        "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
    ]
    """<p>Indicates the start time of the recommendation generation.</p>"""
    generation_completion_time: NotRequired[
        "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
    ]
    """<p>Indicates the completion time of the recommendation generation.</p>"""
    estimated_completion_time: NotRequired[
        "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
    ]
    """<p>Indicates the estimated time for when the recommendation generation will complete.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GenerationSummary:
    out: GenerationSummary = {}  # type: ignore[typeddict-item]
    if data.get("RecommendationId") is not None:
        out["recommendation_id"] = data["RecommendationId"]
    if data.get("GenerationStatus") is not None:
        import capo_cost_explorer.types.generation_status

        out["generation_status"] = (
            capo_cost_explorer.types.generation_status._deserialize_aws_json_1_1(
                data["GenerationStatus"]
            )
        )
    if data.get("GenerationStartedTime") is not None:
        out["generation_started_time"] = data["GenerationStartedTime"]
    if data.get("GenerationCompletionTime") is not None:
        out["generation_completion_time"] = data["GenerationCompletionTime"]
    if data.get("EstimatedCompletionTime") is not None:
        out["estimated_completion_time"] = data["EstimatedCompletionTime"]
    return out
