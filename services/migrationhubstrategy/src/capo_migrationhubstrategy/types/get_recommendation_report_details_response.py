"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#GetRecommendationReportDetailsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.recommendation_report_details
    import capo_migrationhubstrategy.types.recommendation_task_id


class GetRecommendationReportDetailsResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_migrationhubstrategy.types.recommendation_task_id.RecommendationTaskId"
    ]
    """<p> The ID of the recommendation report generation task. See the response of <a>StartRecommendationReportGeneration</a>. </p>"""
    recommendation_report_details: NotRequired[
        "capo_migrationhubstrategy.types.recommendation_report_details.RecommendationReportDetails"
    ]
    """<p> Detailed information about the recommendation report. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRecommendationReportDetailsResponse:
    out: GetRecommendationReportDetailsResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("recommendationReportDetails") is not None:
        import capo_migrationhubstrategy.types.recommendation_report_details

        out["recommendation_report_details"] = (
            capo_migrationhubstrategy.types.recommendation_report_details._deserialize_json(
                data["recommendationReportDetails"]
            )
        )
    return out
