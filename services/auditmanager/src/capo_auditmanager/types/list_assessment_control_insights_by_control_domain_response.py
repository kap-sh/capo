"""Generated from Smithy shape ``com.amazonaws.auditmanager#ListAssessmentControlInsightsByControlDomainResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.control_insights_metadata_by_assessment
    import capo_auditmanager.types.token


class ListAssessmentControlInsightsByControlDomainResponse(TypedDict, closed=True):
    control_insights_by_assessment: NotRequired[
        "capo_auditmanager.types.control_insights_metadata_by_assessment.ControlInsightsMetadataByAssessment"
    ]
    """<p>The assessment control analytics data that the <code>ListAssessmentControlInsightsByControlDomain</code> API returned. </p>"""
    next_token: NotRequired["capo_auditmanager.types.token.Token"]
    """<p>The pagination token that's used to fetch the next set of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(
    data: dict,
) -> ListAssessmentControlInsightsByControlDomainResponse:
    out: ListAssessmentControlInsightsByControlDomainResponse = {}  # type: ignore[typeddict-item]
    if data.get("controlInsightsByAssessment") is not None:
        import capo_auditmanager.types.control_insights_metadata_by_assessment

        out["control_insights_by_assessment"] = (
            capo_auditmanager.types.control_insights_metadata_by_assessment._deserialize_json(
                data["controlInsightsByAssessment"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
