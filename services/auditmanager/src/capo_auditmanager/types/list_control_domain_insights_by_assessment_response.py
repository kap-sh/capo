"""Generated from Smithy shape ``com.amazonaws.auditmanager#ListControlDomainInsightsByAssessmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.control_domain_insights_list
    import capo_auditmanager.types.token


class ListControlDomainInsightsByAssessmentResponse(TypedDict, closed=True):
    control_domain_insights: NotRequired[
        "capo_auditmanager.types.control_domain_insights_list.ControlDomainInsightsList"
    ]
    """<p>The control domain analytics data that the <code>ListControlDomainInsightsByAssessment</code> API returned. </p>"""
    next_token: NotRequired["capo_auditmanager.types.token.Token"]
    """<p>The pagination token that's used to fetch the next set of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListControlDomainInsightsByAssessmentResponse:
    out: ListControlDomainInsightsByAssessmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("controlDomainInsights") is not None:
        import capo_auditmanager.types.control_domain_insights_list

        out["control_domain_insights"] = (
            capo_auditmanager.types.control_domain_insights_list._deserialize_json(
                data["controlDomainInsights"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
