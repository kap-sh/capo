"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#StartRecommendationReportGenerationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.recommendation_task_id


class StartRecommendationReportGenerationResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_migrationhubstrategy.types.recommendation_task_id.RecommendationTaskId"
    ]
    """<p> The ID of the recommendation report generation task. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartRecommendationReportGenerationResponse:
    out: StartRecommendationReportGenerationResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    return out
