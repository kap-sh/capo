"""Generated from Smithy shape ``com.amazonaws.quicksight#DeleteAnalysisResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.timestamp


class DeleteAnalysisResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the deleted analysis.</p>"""
    analysis_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID of the deleted analysis.</p>"""
    deletion_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The date and time that the analysis is scheduled to be deleted.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteAnalysisResponse:
    out: DeleteAnalysisResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("AnalysisId") is not None:
        out["analysis_id"] = data["AnalysisId"]
    if data.get("DeletionTime") is not None:
        import capo_quicksight.types.timestamp

        out["deletion_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["DeletionTime"]
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
