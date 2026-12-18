"""Generated from Smithy shape ``com.amazonaws.continuum#ListDecisionEvidenceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.decision_id
    import capo_continuum.types.next_token


class ListDecisionEvidenceRequest(TypedDict, closed=True):
    decision_id: "capo_continuum.types.decision_id.DecisionId"
    """<p>The ID of the decision, as returned by CreatePackageDecision.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of evidence items to return, from 1 to 100.</p>"""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """<p>The token returned by a previous call, to get the next page of evidence.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDecisionEvidenceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDecisionEvidenceRequest:
    out: ListDecisionEvidenceRequest = {}  # type: ignore[typeddict-item]
    if data.get("decisionId") is not None:
        out["decision_id"] = data["decisionId"]
    else:
        out["decision_id"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
