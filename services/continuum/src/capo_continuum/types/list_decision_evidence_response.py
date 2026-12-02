"""Generated from Smithy shape ``com.amazonaws.continuum#ListDecisionEvidenceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.decision_evidence_page
    import capo_continuum.types.next_token


class ListDecisionEvidenceResponse(TypedDict, closed=True):
    evidence: "capo_continuum.types.decision_evidence_page.DecisionEvidencePage"
    """<p>The evidence recorded for the decision.</p>"""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """<p>The token to pass in the next call to get the next page of evidence. Absent when there is no more evidence.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDecisionEvidenceResponse) -> dict:
    out: dict = {}
    import capo_continuum.types.decision_evidence_page

    out["evidence"] = capo_continuum.types.decision_evidence_page.serialize_json(
        value["evidence"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListDecisionEvidenceResponse:
    out: ListDecisionEvidenceResponse = {}  # type: ignore[typeddict-item]
    if data.get("evidence") is not None:
        import capo_continuum.types.decision_evidence_page

        out["evidence"] = capo_continuum.types.decision_evidence_page.deserialize_json(
            data["evidence"]
        )
    else:
        out["evidence"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
