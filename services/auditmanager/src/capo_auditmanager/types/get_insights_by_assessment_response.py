"""Generated from Smithy shape ``com.amazonaws.auditmanager#GetInsightsByAssessmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.insights_by_assessment


class GetInsightsByAssessmentResponse(TypedDict, closed=True):
    insights: NotRequired[
        "capo_auditmanager.types.insights_by_assessment.InsightsByAssessment"
    ]
    """<p> The assessment analytics data that the <code>GetInsightsByAssessment</code> API returned. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInsightsByAssessmentResponse:
    out: GetInsightsByAssessmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("insights") is not None:
        import capo_auditmanager.types.insights_by_assessment

        out["insights"] = (
            capo_auditmanager.types.insights_by_assessment._deserialize_json(
                data["insights"]
            )
        )
    return out
