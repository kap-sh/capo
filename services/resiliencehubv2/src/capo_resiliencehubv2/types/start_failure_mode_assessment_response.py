"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#StartFailureModeAssessmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.assessment_status
    import capo_resiliencehubv2.types.uuid


class StartFailureModeAssessmentResponse(TypedDict, closed=True):
    assessment_id: NotRequired["capo_resiliencehubv2.types.uuid.Uuid"]
    """<p>The unique identifier of the started assessment.</p>"""
    service_arn: NotRequired["capo_resiliencehubv2.types.arn.Arn"]
    assessment_status: NotRequired[
        "capo_resiliencehubv2.types.assessment_status.AssessmentStatus"
    ]
    """<p>The status of the started assessment.</p>"""
    started_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the assessment started.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartFailureModeAssessmentResponse:
    out: StartFailureModeAssessmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("assessmentId") is not None:
        out["assessment_id"] = data["assessmentId"]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    if data.get("assessmentStatus") is not None:
        import capo_resiliencehubv2.types.assessment_status

        out["assessment_status"] = (
            capo_resiliencehubv2.types.assessment_status._deserialize_json(
                data["assessmentStatus"]
            )
        )
    if data.get("startedAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["started_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp._deserialize_json(
                data["startedAt"]
            )
        )
    return out
