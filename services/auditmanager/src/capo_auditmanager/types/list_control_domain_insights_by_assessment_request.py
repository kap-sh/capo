"""Generated from Smithy shape ``com.amazonaws.auditmanager#ListControlDomainInsightsByAssessmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.max_results
    import capo_auditmanager.types.token
    import capo_auditmanager.types.uuid


class ListControlDomainInsightsByAssessmentRequest(TypedDict, closed=True):
    assessment_id: "capo_auditmanager.types.uuid.UUID"
    """<p>The unique identifier for the active assessment. </p>"""
    next_token: NotRequired["capo_auditmanager.types.token.Token"]
    """<p>The pagination token that's used to fetch the next set of results. </p>"""
    max_results: NotRequired["capo_auditmanager.types.max_results.MaxResults"]
    """<p>Represents the maximum number of results on a page or for an API request call. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListControlDomainInsightsByAssessmentRequest) -> dict:
    out: dict = {}
    return out
